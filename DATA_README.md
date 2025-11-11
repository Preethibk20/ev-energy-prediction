# 📊 Dataset Files Required

## ⚠️ Data Files Not Included

The VED dataset files are **NOT included** in this repository due to their large size (~2-3 GB).

## 📥 Download Instructions

### Quick Setup:

1. **Visit:** https://github.com/gsoh/VED
2. **Download:**
   - `VED_DynamicData_Part1.zip`
   - `VED_DynamicData_Part2.zip`
   - `VED_Static_Data_ICE&HEV.xlsx`
   - `VED_Static_Data_PHEV&EV.xlsx`
3. **Extract** ZIP files to create these folders:
   ```
   VED_DynamicData_Part1/  (22 CSV files)
   VED_DynamicData_Part2/  (32 CSV files)
   ```
4. **Place** Excel files in project root

## 📁 Expected Structure

```
ev-energy-prediction/
├── VED_DynamicData_Part1/
│   ├── 2017-11-06.csv
│   ├── 2017-11-13.csv
│   └── ... (22 files)
├── VED_DynamicData_Part2/
│   └── ... (32 files)
├── VED_Static_Data_ICE&HEV.xlsx
└── VED_Static_Data_PHEV&EV.xlsx
```

## 🚀 Quick Test (Without Full Dataset)

Don't want to download 2-3 GB? 

**Option 1:** Download just 2-4 CSV files for testing
**Option 2:** Run `python test_chatbot.py` (uses minimal data)

## 📖 Detailed Instructions

See **[DATA_SETUP.md](DATA_SETUP.md)** for complete setup guide.

## ❓ Questions?

- **Where to download?** https://github.com/gsoh/VED
- **How much space?** ~2-3 GB
- **Is it required?** Yes, for the app to work
- **Can I use less?** Yes, 2-4 weeks is enough for testing

---

**After downloading, run:** `python test_chatbot.py` to verify setup.
