import os
import psycopg2
import pandas as pd
from google import genai
from google.genai import types

# ---------- SETTINGS (edit these) ----------
DB_NAME = "steamDB"
DB_USER = "postgres"
DB_PASSWORD = "password"   
MODEL = "gemini-3.1-flash-lite"
# The API key is read from the GEMINI_API_KEY environment variable
# -------------------------------------------

##############################SETUP for pandas##############################
pd.set_option("display.max_colwidth", 200)
pd.set_option("display.max_columns", None)

##############################Global variables##############################
#These are the tables that the database is made of
TABLES = ["game", "game_category", "game_developer", "game_genre", "game_publisher",
          "game_tag", "category", "developer", "genre", "publisher",
          "review", "steam_user", "tag"]
MAX_ROWS = 50

##############################SETUP for psycopg2##############################
conn = psycopg2.connect(dbname=DB_NAME, user=DB_USER, password=DB_PASSWORD,
                        host="localhost", port="5432")

##############################Functions that will be used by the AI agent##############################
def Run(query: str, params=None) -> str:
    """run a read-only query and return the result as text."""
    with conn.cursor() as cur:
        try:
            cur.execute(query, params)
            if cur.description is None:
                return "Query ran but returned no table."
            rows = cur.fetchmany(MAX_ROWS)
            if not rows:
                return "No results."
            df = pd.DataFrame(rows, columns=[d[0] for d in cur.description])
            return df.to_string(index=False)
        except psycopg2.Error as e:
            # without this, one bad query breaks every later one DO NOT DELETE PLEASE
            conn.rollback()  
            return f"SQL error: {str(e).strip()}"


def Execute_SQL(Query: str) -> str:
    """Runs a read-only SQL SELECT query on the Steam PostgreSQL database and
    returns the resulting rows as a text table (max 50 rows). Use this for
    filtering, sorting, counting, and joining tables, e.g. games with a
    metacritic_score above 70. Call Get_Schema first if unsure of column names.

    Args:
        Query: A single SQL SELECT statement.
    """
    q = Query.strip().rstrip(";")
    if not q.lower().startswith("select") or ";" in q:
        return "Only a single SELECT statement is allowed."
    return Run(q)


def Search_Keyword(Keyword: str) -> str:
    """Searches the database for a keyword in game names, game descriptions,
    developers, publishers, genres, categories, tags, and review text.
    Returns up to 3 matches from each place. Use when the user mentions a
    word or name and you don't know which table it lives in.

    Args:
        Keyword: The word or phrase to search for.
    """
    pattern = f"%{Keyword}%"
    #The Searches are the only possible places that the keyword can appear in
    searches = [
        ("game names", "SELECT name FROM game WHERE name ILIKE %s LIMIT 3"),
        ("game descriptions", "SELECT name FROM game WHERE short_description ILIKE %s LIMIT 3"),
        ("developers", "SELECT name FROM developer WHERE name ILIKE %s LIMIT 3"),
        ("publishers", "SELECT name FROM publisher WHERE name ILIKE %s LIMIT 3"),
        ("genres", "SELECT name FROM genre WHERE name ILIKE %s LIMIT 3"),
        ("categories", "SELECT name FROM category WHERE name ILIKE %s LIMIT 3"),
        ("tags", "SELECT name FROM tag WHERE name ILIKE %s LIMIT 3"),
        ("reviews", "SELECT review_id, review_text FROM review WHERE review_text ILIKE %s LIMIT 3"),
    ]
    out = ""
    for label, sql in searches:
        res = Run(sql, (pattern,))
        if res != "No results." and not res.startswith("SQL error"):
            out += f"--- Matches in {label} ---\n{res}\n\n"
    if(len(out)!=0):
        return out 
    else:
        return "Nothing in the database matched that keyword."


def Get_Schema(WantedTable: str) -> str:
    """Returns the column names and data types of a table, plus 3 sample rows.
    Use this before writing SQL so you know the exact column names.
    Valid tables: game, game_category, game_developer, game_genre,
    game_publisher, game_tag, category, developer, genre, publisher,
    review, steam_user, tag.

    Args:
        WantedTable: The table name.
    """
    if WantedTable not in TABLES:
        return f"No such table. Valid tables: {', '.join(TABLES)}"
    cols = Run("SELECT column_name, data_type FROM information_schema.columns "
                "WHERE table_name = %s ORDER BY ordinal_position", (WantedTable,))
    sample = Run(f"SELECT * FROM {WantedTable} LIMIT 3")
    return f"Columns:\n{cols}\n\nSample rows:\n{sample}"

##############################Additional Functions to call for information##############################
#Message used at the beginning of the system
def WelcomeMsg():
    print("Welcome User,")
    print("This is the steam agent and you will be able to ask question based on the table and get information that you want")
    print("Such as reviews, game information, and information about the database itself\n")
    print("If you need any help or h please just type help when it prompts for your input and it")
    print("will give additional information.\n")

#Message used when the user ask for help eith h or help
def helpInfo():
    print("Tables in the Database: ")
    print(TABLES)
    print("Gemini model: " + MODEL)
    print("This AI-Agent is used to answer questions about the database and based on the database")
    print("Some questions or prompt you can ask are \"What tables are there?\", \"What is the highest rated game\", \"Compare the highest and lowest rated game\",")
    print("\"Give me a review of 'gamename'\", or \"What is the rating of this game\".")
    print("\nFor any set up queries please look into the readme file in the Github or the setup guide with this URL: 'https://github.com/flor4lis/Steam-AI-Agent/blob/main/CSE%20412%20Final%20Report%20-%20Team%2018.pdf'\n")
    return

##############################Information given to AI agent on how to behave##############################
SYSTEM_PROMPT = (
    "You are an assistant for a Steam games PostgreSQL database. "
    "Use the tools to answer questions, never guess data. If you are unsure of "
    "column names, call Get_Schema first. If a query errors, read the error and "
    "try a corrected query. Keep answers short and clear."
)

##############################Main fo code that will have the AI agent and connect it to tools and get user input##############################
def main():
    #READ THE API KEY FROM ENVIRONMENT VARIABLE
    #api_key = os.getenv("GEMINI_API_KEY")
    client = genai.Client() 
    chat = client.chats.create(
        model=MODEL,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            tools=[Execute_SQL, Search_Keyword, Get_Schema],  
        ),
    )
    WelcomeMsg()
    print("Steam DB agent ready. Type 'quit' or 'q' to exit.\n")
    while True:
        user = input("You: ").strip()
        if user.lower() in ("quit", "exit", "q"):
            print("Goodbye")
            break
        if not user:
            continue
        if user.lower() =="help" or user.lower() == "h":
            helpInfo()
            continue
        try:
            reply = chat.send_message(user)
            print(f"\nAgent: {reply.text}\n")
        except Exception as e:
            print(f"\n[Error talking to Gemini: {e}]\n")

if __name__ == "__main__":
    main()
