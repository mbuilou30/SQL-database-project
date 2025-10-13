
# create_readme.py

readme_content = """# Insurance Data Analysis Project

This project analyzes an insurance dataset to explore relationships between **age, smoking habits, and regional insurance charges**.  
It also visualizes the **average insurance charges per region** for individuals aged 32 and above.

---

## 📊 Project Overview
The script performs the following tasks:
1. **Imports and sets up** all required Python libraries.  
2. **Loads** the `insurance.csv` dataset.  
3. **Filters** data to identify smokers over 30 years old.  
4. **Calculates** the average insurance charges by region for individuals aged 32 and older.  
5. **Visualizes** the average charges using a bar graph.

---

## 🧠 Key Features
- Displays a subset of data for smokers older than 30.
- Groups data by region and computes mean insurance charges.
- Generates a clean, color-coded bar graph to visualize regional averages.
- Uses **Matplotlib** and **Seaborn** for professional data visualization.

---

## 🧩 Libraries Used

| Library | Purpose |
|----------|----------|
| pandas | Data manipulation and reading the CSV file |
| matplotlib | Plotting graphs and visualizations |
| seaborn | Enhancing the appearance of graphs |
| numpy | Numerical and statistical operations |
| os | File and path operations |

To install the dependencies, run:
```bash
pip install pandas matplotlib seaborn numpy
