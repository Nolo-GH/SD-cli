# SPEC.md

## Project Name
SD-cli Trip Scheduler

## Description
A command-line tool that generates a simple travel schedule based on a destination, number of days, and number of activities

## Features
- User inputs destination
- User inputs number of days
- Imput activities
- Generates itinerary with making activities randomly
- Saves itinerary to file

## Inputs
- City (string)
- Number of days (integer)
- Activities (String)

## Outputs
- Printed itinerary
- Saved text file

## Constraints
- CLI only (no GUI)
- No external APIs

## Example
Input:
Paris, 3

Output:
Day 1: Explore Paris
- Lunch in Francette
- Visit Tour eiffel
- Paris-saint germain game
Day 2: Explore Paris
- Visit Arc de triomph
- Visit Notre Dame
- Visit Sainte chappelle
Day 3: Explore Paris
- shopping at galery la fayette
- Rooftop
- visit paris.fc stadium
