# Data Management

Organize and version your ML datasets.

## Directory Structure

```
data/
├── raw/           # Original, unprocessed data
├── processed/     # Cleaned and prepared data
└── external/      # Data from external sources
```

## Best Practices

### 1. Never Modify Raw Data
- Keep original data in `raw/`
- Always create copies for processing

### 2. Version Your Data
- Use Git LFS for large files
- Or use DVC (Data Version Control)
- Tag data versions

### 3. Document Your Data
- Create README for each dataset
- Document data sources
- Note any transformations

### 4. Data Quality Checks
- Check for missing values
- Validate data types
- Check for outliers
- Ensure consistency

## Example Workflow

1. **Raw Data**: Place original files in `raw/`
2. **Processing**: Create scripts to clean data
3. **Processed Data**: Save cleaned data to `processed/`
4. **Training**: Use processed data for training

## Tools

- **DVC**: Version control for data
- **Git LFS**: Store large files in Git
- **Pandas**: Data manipulation
- **Great Expectations**: Data validation
