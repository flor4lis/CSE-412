# Steam AI Agent

#### CSE 412: Database Management - Team 18

## Overview:

The Steam AI Agent is a terminal-based AI chatbot that uses the Google Gemini API to interact with the user and references the database to answer any requests/questions from the user related to Steam games and reviews.

Written in Python using Google's Gemini model, the chatbot runs on a PostgreSQL database. When a question comes in, Gemini reads it and decides which of its three tools to use: one shows a table's columns, one searches for a keyword across the database, and one runs a SQL query. The output then returns to Gemini, which outputs the answer in the user's terminal.

The database contains over 7,200 games and 1.8 million Steam reviews from 1.5 million Steam users, across 13 tables. The rest of the guide can be found within the [Final Report](https://docs.google.com/document/d/1gWAifo8IiudkHd8FuHOQW00mQWrYYEYFDwDcDtXOsW4/edit?usp=sharing), and covers how to set up the database and properly use the agent.

## Needed Libraries:

google-genai, psycopg2-binary, and pandas

#### To install, use:

    pip install google-genai psycopg2-binary pandas

## Database:

The database dump can be found in this repository as a zip file.

In order to be able to use the dump file, you must first unzip it and follow the directions in the [Final Report](https://docs.google.com/document/d/1gWAifo8IiudkHd8FuHOQW00mQWrYYEYFDwDcDtXOsW4/edit?usp=sharing).

## Program

You can create a clone of the repository and then run the python program with proper credentials along with setting up the API key.

You need to set the API key in the terminal, example: powershell: $env:GEMINI_API_KEY="your-key-here"
