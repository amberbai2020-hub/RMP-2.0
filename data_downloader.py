import base64
import random
import time
import pandas as pd
import requests

# 1. Setup: Georgetown's ID (355) encoded for Rate My Professors' server
SCHOOL_ID = base64.b64encode(b"School-355").decode()
URL = "https://www.ratemyprofessors.com/graphql"
HEADERS = {
    "Authorization": "Basic dGVzdDp0ZXN0",
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    ),
    "Content-Type": "application/json",
    "Referer": "https://ratemyprofessors.com",
}

# 2. The exact message format RMP's server expects (no need to touch this!)
QUERY = """
query TeacherSearchPaginationQuery($count: Int!, $cursor: String, $query: TeacherSearchQuery!) {
  search: newSearch {
    teachers(query: $query, first: $count, after: $cursor) {
      pageInfo {
        hasNextPage
        endCursor
      }
      edges {
        node {
          legacyId
          firstName
          lastName
          department
          avgRating
          avgDifficulty
          numRatings
          wouldTakeAgainPercent
        }
      }
    }
  }
}
"""


def download_georgetown_data():
  all_professors = []
  cursor = None
  keep_going = True

  print("Starting download from Rate My Professors...")

  while keep_going:
    # Ask for 100 professors at a time
    variables = {
        "count": 100,
        "cursor": cursor,
        "query": {"text": "", "schoolID": SCHOOL_ID, "fallback": True},
    }

    response = requests.post(
        URL, json={"query": QUERY, "variables": variables}, headers=HEADERS
    )

    # Stop if blocked or an error happens
    if response.status_code != 200:
      print(f"Stopped! Server returned status code: {response.status_code}")
      break

    # Unpack the data
    data = response.json()["data"]["search"]["teachers"]
    for item in data["edges"]:
      all_professors.append(item["node"])

    # Check if there is another page of professors to grab
    keep_going = data["pageInfo"]["hasNextPage"]
    cursor = data["pageInfo"]["endCursor"]

    print(f"Downloaded {len(all_professors)} professors so far...")
    time.sleep(random.uniform(0.5, 1.0))  # Pause briefly so we don't get blocked

  # 3. Turn it straight into a normal pandas DataFrame!
  df = pd.DataFrame(all_professors)

  # Save as a CSV so you can open it anywhere and load it easily later
  if len(df) > 0:
    df.to_csv("georgetown_profs.csv", index=False)
    print("Done! Saved everything to 'georgetown_profs.csv'")

  return df


# Run the function
df = download_georgetown_data()
df.head()
