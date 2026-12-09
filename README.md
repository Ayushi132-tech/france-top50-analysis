
# France Top 50 Playlist Analysis

## About the Project

Music trends change over time, and every track has its own characteristics. For this project, I am exploring a France Top 50 playlist dataset to understand its tracks, popularity, duration, explicit-content labels, and release formats.

I built an interactive dashboard using Python to make the dataset easier to explore. Instead of looking through rows of data manually, users can apply filters and view charts to compare different groups of tracks.

## Project Objectives

The main goals of this project are to:

- Explore the popularity and duration of tracks in the playlist.
- Compare tracks marked as explicit with those marked as clean.
- Examine the distribution of singles and albums.
- Explore differences between track duration and popularity.
- Understand how playlist rank and date filters affect the displayed data.
- Present the data in a simple and interactive format.

## Dataset

The project uses `Atlantic_France.csv`.

The dataset contains information such as:

- Date
- Playlist position
- Song title and artist
- Popularity score
- Track duration
- Album type
- Total tracks in an album
- Explicit-content status
- Album cover URL

These fields help explore different characteristics of the tracks included in the dataset.

## Tools Used

- **Python** — for working with the data
- **Pandas** — for data cleaning and analysis
- **Streamlit** — for building the interactive dashboard
- **Plotly** — for creating charts and visualizations

## Dashboard Features

The dashboard includes the following features:

- **Date range filter:** View data for a selected period.
- **Playlist rank filter:** Explore different ranking ranges, such as Top 10, Top 25, and Top 50.
- **Explicit-content filter:** Compare all tracks, explicit tracks, and clean tracks.
- **Album type filter:** Explore singles and albums.
- **Summary metrics:** View track counts, average popularity, duration, and explicit-content share.
- **Interactive charts:** Explore content categories, duration, popularity, and album size.
- **Data preview:** View the filtered records and check missing values.

## What I Am Exploring

This project looks at several questions:

- How are explicit and clean tracks distributed in the dataset?
- How do popularity scores vary across tracks?
- What differences can be observed between singles and albums?
- Is there an observable relationship between track duration and popularity?
- How does the selected date or playlist rank affect the results?

The dashboard helps explore these questions, but the actual findings should be based on the data and the analysis results.

## Limitations

This is an exploratory project based on the available playlist dataset.

Explicit-content labels do not directly measure audience sensitivity. Similarly, popularity scores and release formats alone cannot establish audience preferences or explain why a track is popular. The results should therefore be interpreted carefully.

## Current Progress

The interactive dashboard has been created, and its main charts and filters have been tested. I am continuing to improve the documentation, explore the dataset, and prepare the project for deployment.

## Future Improvements

- Perform more detailed statistical analysis.
- Add further insights based on the dataset.
- Improve chart descriptions and dashboard usability.
- Deploy the dashboard online.
- Document the findings and limitations more thoroughly.
