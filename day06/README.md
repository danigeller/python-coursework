# Day 06 – Protein Sequence Comparison and Heatmap

## About the Project

For this assignment, I continued working on my protein sequence comparison web application from Day 04 and Day 05.

The original application allows users to upload a FASTA file, compare protein sequences, view percentage identity and difference values, and download the results as an Excel file.

For Day 06, I added a new feature that displays the comparison results as a heatmap.

## New Feature – Percentage Identity Heatmap

I used the matplotlib library to create a heatmap that makes it easier to visualize the percentage identity between different proteins.

The heatmap includes:

- Protein names on both axes.
- Percentage identity values inside each cell.
- A color scale from 0% to 100%.
- A diagonal showing 100% identity for each protein compared to itself.
- An option to download the heatmap as a PNG image.

All previous features and sequence comparison calculations were kept unchanged.

## Results

I tested the application using my original FASTA file containing eight opsin proteins.

The application performed 28 pairwise comparisons and displayed the results in both a table and a heatmap.

I also successfully downloaded the heatmap as a PNG image.

## Using AI

I used GitHub Copilot in VS Code to help me extend the existing application.

First, I asked Copilot to copy the previous project into the day06 folder without modifying the original files.

Then, I asked Copilot to create a percentage identity heatmap, display it below the results table, and add an option to download it as a PNG image.

I also asked Copilot to keep the existing calculations and features unchanged and update the required Python libraries.

## Automated Tests

I kept the five automated tests from Day 05 and added two new tests:

- Checking that the identity matrix is symmetric and contains 100% values on its diagonal.
- Checking that the generated heatmap is encoded as a PNG image.

All seven tests passed successfully.

## How to Run the Application

Open the main repository folder in VS Code and run the following commands in the terminal:

```bash
python -m pip install -r day06/requirements.txt
python day06/app.py
```

Open your browser and go to:

http://127.0.0.1:5000/

On macOS, port 5000 may already be in use. If so, run the application on port 5001 instead:

```bash
python -m flask --app day06/app.py run --port 5001
```

Then open http://127.0.0.1:5001 in your browser.

Upload a FASTA file and click **Compare Sequences**.

You can download the comparison results as an Excel file and the heatmap as a PNG image.

The example file `day06/opsin_sequences.fasta` can be used to test the application.

To stop the application, press Ctrl+C in the terminal.

## How to Run the Tests

From the main repository folder, run:

```bash
python -m pip install pytest
python -m pytest day06/test_app.py -q
```

Expected result: 7 passed.