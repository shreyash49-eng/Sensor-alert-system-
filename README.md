# Sensor-alert-system-
Python temperature sensor monitoring simulator, prep for Arduino integration

# Sensor Alert System (Python Simulator)

A Python program that simulates a temperature sensor monitoring system — reads a series of temperature values and classifies each one as **Normal**, **Warning**, or **Critical**, then reports a summary count.

## Why I built this

I'm a 1st-year BTech AI/ML student learning to build embedded/hardware-adjacent systems. This project simulates sensor data in Python first, before I move it onto real hardware (Arduino) — the exact same classification logic will run on a real temperature sensor once my kit arrives. This project was my way of learning core Python (variables, functions, loops, conditionals) by building something with a real purpose instead of isolated exercises.

## What it does

- Stores a list of temperature readings
- Classifies each reading:
  - Below 40°C → Normal
  - 40–60°C → Warning
  - Above 60°C → Critical
- Prints each reading with its status
- Counts and reports total Normal / Warning / Critical readings

## Concepts used

- Functions and `return` values
- `for` loops iterating over a list
- Conditional logic (`if` / `elif` / `else`)
- Counter pattern for tallying results
- f-strings for formatted output

## Example output

20°C -> Normal
30°C -> Normal
32°C -> Normal
35°C -> Normal
24°C -> Normal
45°C -> Warning!
36°C -> Normal
28°C -> Normal
14°C -> Normal
40°C -> Warning!

Summary: 8 Normal, 2 Warning!, O Critical!!!

## Next steps

- Replace simulated data with real readings from an Arduino temperature sensor
- Add min/max/average temperature stats
- Log readings to a file
