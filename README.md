Copyright (c) 2026 Samuel Plamondon

## Overview

This script is a simple way to reorder lists of compounds so that all sets of stereoisomers are grouped together. This is particularly helpful for patent preparation.

## Algorithm

The script first converts all SMILES strings in the input list to both isomeric and non-isomeric canonical SMILES format using RDKit. The list is iterated through in the original order, and at each row, a search is performed to see if any other compounds in the list have a matching non-isomeric canonical SMILES. Any compound that matches the row X entry will be moved up so that it is placed directly subsequent to row X (or to the previous compound that matched with the row X entry, if there are multiple matches). The output list will therefore contain the compounds in the same order as they were originally, excepting groups of stereoisomers, which will appear in a group following the position of the first stereoisomer in the group.

## Input

The input file must be in CSV format and must contain a column of valid SMILES strings. Other columns may be present. A header row must be present.

The input filename, header row name, and output filename are input via the CLI.

## Output

The output is a CSV file containing all the rows and columns of the input CSV file, but with the rows re-ordered as described above.
