# 📊 Dataset Setup Guide

## Why Data Files Are Not Included

The VED (Vehicle Energy Dataset) files are **NOT included** in this repository because:

1. **Size** - Dataset is ~2-3 GB (too large for GitHub)
2. **GitHub Limits** - 100MB per file limit
3. **Licensing** - Dataset has its own repository
4. **Best Practice** - Large datasets should be downloaded separately

---

## 📥 How to Download Dataset

### Method 1: Official VED Repository (Recommended)

1. **Visit VED Repository**
   - URL: https://github.com/gsoh/VED
   - Official source maintained by dataset creators

2. **Download Files**
   
   **Required Files:**
   - `VED_DynamicData_Part1.zip` (~800 MB)
   - `VED_DynamicData_Part2.zip` (~1.2 GB)
   - `VED_Static_Data_ICE&HEV.xlsx` (~50 KB)
   - `VED_Static_Data_PHEV&EV.xlsx` (~10 KB)

3. **Extract to Project Root**
   ```
   ev-energy-prediction/
   ├── VED_DynamicData_Part1/
   │   ├── 2017-11-06.csv
   │   ├── 2017-11-13.csv
   │   ├── 2017-11-20.csv
   │   └── ... (22 CSV files total)
   │
   ├── VED_DynamicData_Part2/
   │   ├── 2018-05-07.csv
   │   ├── 2018-05-14.csv
   │   └── ... (32 CSV files total)
   │
   ├── VED_Static_Data_ICE&HEV.xlsx
   └── VED_Static_Data_PHEV&EV.xlsx
   ```

4. **Verify Structure**
   ```bash
   # Windows PowerShell
   Get-ChildItem VED_DynamicData_Part1/*.csv | Measure-Object
   # Should show 22 files
   
   Get-ChildItem VED_DynamicData_Part2/*.csv | Measure-Object
   # Should show 32 files
   ```

---

## 🚀 Quick Test Without Full Dataset

Don't want to download 2-3 GB? You can test with minimal data:

### Option A: Use Sample Files (Fastest)

1. **Create folders**
   ```bash
   mkdir VED_DynamicData_Part1
   mkdir VED_DynamicData_Part2
   ```

2. **Download just 2-4 CSV files** from VED repository
   - Place in `VED_DynamicData_Part1/`

3. **Download Excel files** (small, ~60 KB total)
   - `VED_Static_Data_ICE&HEV.xlsx`
   - `VED_Static_Data_PHEV&EV.xlsx`

4. **Modify code to use fewer weeks**
   
   In `app.py`, line ~76:
   ```python
   # Change from:
   predictor.load_data(sample_weeks=4)
   
   # To:
   predictor.load_data(sample_weeks=2)  # Use only 2 weeks
   ```

### Option B: Use Test Script

Run the test with minimal data:
```bash
python test_chatbot.py
# Uses only 1 week of data
```

---

## 📋 Dataset Details

### VED_DynamicData_Part1/
- **Files:** 22 CSV files
- **Period:** November 2017 - April 2018
- **Size:** ~800 MB
- **Format:** Weekly driving data
- **Columns:** 22 (speed, RPM, fuel rate, etc.)

### VED_DynamicData_Part2/
- **Files:** 32 CSV files
- **Period:** May 2018 - November 2018
- **Size:** ~1.2 GB
- **Format:** Weekly driving data
- **Columns:** Same as Part1

### VED_Static_Data_ICE&HEV.xlsx
- **Size:** ~50 KB
- **Content:** Vehicle specifications for gasoline and hybrid vehicles
- **Vehicles:** 356 vehicles
- **Columns:** VehId, Make, Model, Year, EngineType, Weight, etc.

### VED_Static_Data_PHEV&EV.xlsx
- **Size:** ~10 KB
- **Content:** Vehicle specifications for plug-in hybrid and electric vehicles
- **Vehicles:** 27 vehicles
- **Columns:** Same as ICE&HEV file

---

## ⚙️ Configuration

### Adjust Data Loading

In `energy_prediction_model.py` or `app.py`:

```python
# Load all data (54 weeks)
predictor.load_data(sample_weeks=54)

# Load 4 weeks (default, ~30 seconds)
predictor.load_data(sample_weeks=4)

# Load 2 weeks (faster, ~15 seconds)
predictor.load_data(sample_weeks=2)

# Load 1 week (quickest, ~5 seconds)
predictor.load_data(sample_weeks=1)
```

**Trade-off:**
- More weeks = Better model accuracy
- Fewer weeks = Faster training

---

## 🔍 Verify Dataset

After downloading, verify everything is correct:

### Check File Count
```bash
# Windows PowerShell
(Get-ChildItem VED_DynamicData_Part1/*.csv).Count
# Should output: 22

(Get-ChildItem VED_DynamicData_Part2/*.csv).Count
# Should output: 32
```

### Check File Sizes
```bash
# Windows PowerShell
Get-ChildItem VED_DynamicData_Part1/*.csv | Measure-Object -Property Length -Sum
# Total should be ~800 MB

Get-ChildItem VED_DynamicData_Part2/*.csv | Measure-Object -Property Length -Sum
# Total should be ~1.2 GB
```

### Test Loading
```bash
python test_chatbot.py
# Should load data successfully
```

---

## ❓ FAQ

### Q: Do I need all 54 weeks of data?
**A:** No! The app works with any number of weeks. Use 2-4 weeks for testing, more for better accuracy.

### Q: Can I use only Part1 or Part2?
**A:** Yes! The code will work with whatever CSV files are in the folders. Just adjust `sample_weeks` accordingly.

### Q: What if I don't have the Excel files?
**A:** The Excel files are small (~60 KB) and necessary. They contain vehicle specifications. Download them separately if needed.

### Q: Can I use my own driving data?
**A:** Yes! Format your data to match VED CSV structure and place in the folders.

### Q: Where can I get the dataset?
**A:** Official source: https://github.com/gsoh/VED

### Q: Is the dataset free?
**A:** Yes! Licensed under Apache 2.0, free for research and commercial use.

---

## 🆘 Troubleshooting

### "File not found" error
- Check folder names match exactly: `VED_DynamicData_Part1` (not Part_1)
- Verify CSV files are directly in folders (not in subfolders)
- Check Excel files are in project root

### "No CSV files found"
- Ensure you extracted the ZIP files
- Check files have `.csv` extension
- Verify folder structure matches above

### "Out of memory" error
- Reduce `sample_weeks` parameter
- Use fewer CSV files
- Close other applications

### "Data loading takes too long"
- Normal for first load (~30 seconds for 4 weeks)
- Subsequent loads are cached (instant)
- Reduce `sample_weeks` for faster loading

---

## 📊 Dataset Citation

If you use this dataset, please cite:

```
Geunseob (GS) Oh, David J. LeBlanc, Huei Peng
"Vehicle Energy Dataset (VED), A Large-scale Dataset for Vehicle Energy Consumption Research"
IEEE Transactions on Intelligent Transportation Systems (T-ITS), 2020
DOI: 10.1109/TITS.2020.3035596
```

**Paper:** https://doi.org/10.1109/TITS.2020.3035596  
**ArXiv:** https://arxiv.org/pdf/1905.02081.pdf  
**Dataset:** https://github.com/gsoh/VED

---

## ✅ Ready to Go!

Once you have the data files:

1. ✅ Folders created
2. ✅ CSV files extracted
3. ✅ Excel files in place
4. ✅ Structure verified

**Run the app:**
```bash
python -m streamlit run app.py
```

**Or test first:**
```bash
python test_chatbot.py
```

---

**Need help?** Open an issue on GitHub or check the VED repository documentation.
