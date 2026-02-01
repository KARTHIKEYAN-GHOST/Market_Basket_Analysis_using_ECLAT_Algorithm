# Market Basket Analysis using ECLAT Algorithm

    This project implements Market Basket Analysis using the ECLAT (Equivalence Class Transformation) algorithm to discover frequent itemsets from transactional data.

    The implementation uses the pyECLAT library on the Market Basket Optimisation dataset to identify items that are frequently purchased together.

## Problem Statement

    Retailers want to understand customer purchasing patterns to:

    Optimize product placement

    Design bundle offers

    Improve cross-selling strategies

    Market Basket Analysis helps uncover these patterns by finding frequent item combinations.

## Dataset

    File: Market_Basket_Optimisation.csv

    Format: Each row represents a transaction

    Columns: Items purchased in a single transaction

    Missing items are represented as empty cells

## Tech Stack

    Python

    pandas

    NumPy

    pyECLAT

    Matplotlib (imported, not heavily used)

## Algorithm Used: ECLAT

    ECLAT is a frequent itemset mining algorithm that:

    Uses a vertical data layout

    Works with transaction ID sets

    Is efficient for large transactional datasets

### Why ECLAT?

    Faster than Apriori in many cases

    Avoids repeated database scans

    Simple support-based pruning

## Project Workflow

    Load transactional dataset

    Initialize ECLAT instance

    Inspect unique items

    Apply ECLAT with support thresholds

    Extract frequent itemsets and supports