# City Energy Analysis (2023)

This project analyzes energy consumption patterns across different zones in a city. 
It includes trends, correlations, and the effect of special events on energy usage.

## Dataset

The project uses two datasets:

1. **city_energy_2023.csv**  
   - Columns: `Date`, `ZoneID`, `AvgTemperature`, `Humidity`, `SpecialEvent`, `EnergyConsumption`  
   - Contains daily energy consumption data for different zones along with weather and event information.

2. **city_energy_summary.csv**  
   - Columns: `City`, `Year`, `Month`, `Population`, `EnergyConsumption`, `RenewableShare`  
   - Contains monthly city-level summaries.

## How to Run

1. Make sure you have **Python 3** installed.  
2. Install required packages:

```bash
pip install pandas matplotlib seaborn
````

3. Open `03_visualizations_final.ipynb` in VS Code.
4. Run all cells.
5. Plots will be saved in the `figs/` folder automatically.

## Key Insights

* **Monthly Energy Trends**: Energy consumption is higher in December, lower in July & August.
* **Feature Correlation**: `AvgTemperature` and `EnergyConsumption` show negative correlation.
* **Special Events**: Energy usage is higher on event days compared to normal days.

## Sample Plots

1. **Monthly Energy Usage**
   ![Monthly Energy Line](figs/monthly_energy_line.png)

2. **Feature Correlation Heatmap**
   ![Feature Correlation](figs/feature_correlation.png)

3. **Event vs Non-Event**
   ![Event vs Non-Event](figs/event_vs_non_event.png)

## GitHub & LinkedIn

* All notebooks, scripts, and this README.md are uploaded to the [GitHub Repository](https://github.com/your-username/your-repo-name).
* Key insights and plots can also be shared on LinkedIn to showcase the project.



