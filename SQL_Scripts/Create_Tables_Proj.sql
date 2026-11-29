create table category (category_id int NOT NULL,
						name Varchar(100) Not NULL);

create table developer (developer_id int NOT NULL,
						name Varchar(500) Not NuLL);

create table game (app_id integer NOT NULL, 
					name Varchar(500) Not NULL,
					release_date DATE null,
					required_age integer null,
					price_usd DECIMAL(15,2) NULL,
					dlc_count integer NULL,
					metacritic_score integer NULL,
					positive_votes integer null,
					negative_votes integer null,
					owners_min integer null,
					owners_max integer null,
					peak_ccu integer null,
					achievements integer null,
					recommendations integer null,
					avg_playtime_forever integer null,
					median_playtime_forever integer null,
					on_windows boolean null,
					on_mac boolean null,
					on_linux boolean null,
					short_description varchar(1000) null,
					ingest_run_id integer not null);

create table game_category (app_id integer NOT NULL,
							category_id int NOT NULL);

create table game_developer (app_id integer NOT NULL,
							developer_id int NOT NULL);

create table game_genre (app_id integer NOT NULL,
						genre_id int Not NULL);

create table game_publisher (app_id integer NOT NULL,
							publisher_id integer NOT null);

create table game_tag (app_id integer NOT NULL,
					tag_id integer Not NULL,
					vote integer Not null);

create table genre (genre_id integer not null,
					name varchar(100) not null);

create table publisher (publisher_id integer not null,
					name varchar(100) not null);


create table review (review_id integer not null,
					app_id integer not null,
					steamid bigint not null,
					language varchar(100) not null,
					review_text text null,
					created_at timestamp not null,
					updated_at timestamp not null,
					voted_up boolean not null,
					votes_up integer not null,
					votes_funny integer null,
					weighted_vote_score float not null,
					comment_count integer not null,
					steam_purchase boolean not null,
					recieved_for_free boolean not null,
					written_during_early_access boolean not null,
					playtime_forever_min integer not null,
					playtime_last_2wk_min integer not null,
					playtime_at_review_min integer null,
					last_played_at timestamp null,
					ingest_run_id integer not null);

create table steam_user (steamid bigint not null,
						num_games_owned integer not null,
						num_reviews integer not null,
						ingest_run_id integer not null);

create table tag (tag_id integer not null,
				name varchar(100) not null);


