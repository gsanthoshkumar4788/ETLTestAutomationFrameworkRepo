import pytest
import pandas as pd

# Fixture to load target.csv once and reuse in all tests
@pytest.fixture(scope="module")
def target_df():
    return pd.read_csv("target1.csv", sep=",")


# Test for duplicates
def test_no_duplicates(target_df):
    count = target_df.duplicated().sum()
    assert count == 0, f"Duplicates Found: {count} rows - Please Verify"


# Test that target file is not empty
def test_target_not_empty(target_df):
    assert not target_df.empty, "Target file is empty - please verify the ETL Process"


# Test deptno column for null values
def test_deptno_not_null(target_df):
    assert "deptno" in target_df.columns, "Column 'deptno' is missing in target file"
    is_null = target_df['deptno'].isnull().any()
    assert not is_null, "Column 'deptno' contains NULL values - Please check"


# Test eno column for uniqueness (primary key check)
def test_eno_unique(target_df):
    assert "eno" in target_df.columns, "Column 'eno' is missing in target file"
    total_count = target_df['eno'].count()
    unique_count = target_df['eno'].nunique()
    assert total_count == unique_count, "Column 'eno' contains duplicate values - please check"
