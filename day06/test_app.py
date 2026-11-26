import base64

import pytest

from app import (
    compare_sequences,
    create_heatmap,
    create_identity_matrix,
    read_protein_sequences,
)


def test_reads_valid_fasta_sequences():
    # Valid FASTA input returns the named protein sequences.
    fasta_text = ">protein_a\nACDE\n>protein_b\nFGHI\n"

    assert read_protein_sequences(fasta_text) == {
        "protein_a": "ACDE",
        "protein_b": "FGHI",
    }


def test_rejects_fasta_with_only_one_sequence():
    # At least two sequences are required for comparison.
    fasta_text = ">protein_a\nACDE\n"

    with pytest.raises(ValueError, match="at least two sequences"):
        read_protein_sequences(fasta_text)


def test_rejects_invalid_amino_acid_characters():
    # A gap character is not an allowed amino acid residue.
    fasta_text = ">protein_a\nAC-D\n>protein_b\nFGHI\n"

    with pytest.raises(ValueError, match="not valid protein residues"):
        read_protein_sequences(fasta_text)


def test_identical_sequences_have_100_percent_identity():
    # Comparing a protein sequence with itself yields complete identity.
    results = compare_sequences({"protein_a": "ACDE", "protein_b": "ACDE"})

    assert results[0]["Identity (%)"] == 100


def test_three_sequences_produce_three_pairwise_comparisons():
    # Three unique proteins produce one comparison for each unique pair.
    results = compare_sequences(
        {"protein_a": "ACDE", "protein_b": "ACDF", "protein_c": "ACDG"}
    )

    assert len(results) == 3


def test_identity_matrix_is_symmetric_with_100_percent_diagonal():
    sequences = {
        "protein_a": "ACDE",
        "protein_b": "ACDF",
        "protein_c": "ACDG",
    }
    results = compare_sequences(sequences)

    names, matrix = create_identity_matrix(sequences, results)

    assert names == ["protein_a", "protein_b", "protein_c"]
    assert [matrix[index][index] for index in range(3)] == [100.0, 100.0, 100.0]
    assert matrix[0][1] == matrix[1][0]
    assert matrix[0][2] == matrix[2][0]


def test_heatmap_is_encoded_as_png():
    sequences = {"protein_a": "ACDE", "protein_b": "ACDE"}
    results = compare_sequences(sequences)

    heatmap_data = create_heatmap(sequences, results)
    png_bytes = base64.b64decode(heatmap_data)

    assert png_bytes.startswith(b"\x89PNG")
