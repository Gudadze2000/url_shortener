from dotenv import load_dotenv
from pymongo import AsyncMongoClient
import os 
import asyncio

load_dotenv()  


async def main():
    uri = os.getenv("DATABASE_CONNECTION_URI")
    client = AsyncMongoClient(uri)
    try:
        database = client.get_database('sample_mflix')
        movies = database.get_collection('movies')


        query = {"title": "The Italian"}
        movie = await movies.find_one(query)

        print(movie)

        await client.close()
    except Exception as e: 
        raise Exception(f"Unable to find the document due to the following error: {e}")

asyncio.run(main())
