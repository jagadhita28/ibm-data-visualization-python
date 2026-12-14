#!/usr/bin/env python
# coding: utf-8

# # __Table of Contents__
# 
# <ol>
#     <li><a href="#Scenario">Scenario</a></li>
#     <li><a href="#Components-of-the-report-items">Components of the report items</a></li>
#     <li><a href="#Dataset-Variables">Dataset Variables</a></li>
#     <li><a href="#Requirements-to-create-the-dashboard">Requirements to create the dashboard</a></li>
#     <li><a href="#Importing-Required-Libraries">Importing Required Libraries</a></li>
#     <li><a href="#Importing-Data">Importing Data</a></li>
#     <li><a href="#Tasks-to-be-performed">Tasks to be performed</a></li>
# </ol>
# 

# ## Scenario
# 
# The objective of this part of the Final Assignment is to analyze the historical trends in automobile sales during recession periods, as you did in the previous part. The goal is to provide insights into how the sales of XYZAutomotives, a company specializing in automotive sales, were affected during times of recession.
# 
# In this final assignment, you will have the opportunity to demonstrate the **Dashboarding** skills you have acquired in this course.
# 
# This lab aims to assess your abilities in creating various visualizations using __*Plotly and Dash*__. As a data scientist, you have been given a task to prepare a report on your finding from Automobile Sales data analysis. You decided to develop a dashboard representing two main reports:
# 
# - Yearly Automobile Sales Statistics
# - Recession Period Statistics
# 
# _NOTE_: Year range is between 1980 and 2013.

# ## Components of the report items
# 
# __1. Yearly Automobile Sales Statistics__
# 
# This report mainly consists of the following items:
# 
# - **Yearly Automobile Sales Using Line Chart for the Whole Period (line chart)**: This line chart displays the average automobile sales for each year across the entire period.
# - **Total Monthly Automobile Sales Using Line Chart (line chart)**: This line chart displays the total monthly automobile sales for the selected year.
# - **Average Vehicles Sold by Vehicle Type in the Selected Year (bar chart)**: This bar chart shows the average number of vehicles sold for each vehicle type in the selected year.
# - **Total Advertisement Expenditure for Each Vehicle Using Pie Chart (pie chart)**: This pie chart represents the total advertising expenditure for each vehicle type in the selected year.
# 
# __2. Recession Period Statistics__
# 
# - **Average Automobile Sales Fluctuation Over Recession Period (Year-wise)**: This line chart shows the average automobile sales for each year during recession periods.
# - **Average Number of Vehicles Sold by Vehicle Type**: This bar chart displays the average number of vehicles sold for each vehicle type during recession periods.
# - **Total Expenditure Share by Vehicle Type During Recessions**: This pie chart represents the total advertising expenditure share by vehicle type during recession periods.
# - **Effect of Unemployment Rate on Vehicle Type and Sales**: This bar chart shows the effect of unemployment rate on automobile sales by vehicle type during recession periods.

# ## Dataset Variables
# 
# The dataset includes the following variables:
# 
# 1. `Date`: The month end date of sales observation.
# 2. `Recession`: A binary variable indicating recession perion; 1 means it was recession, 0 means it was normal.
# 3. `Automobile_Sales`: The number of vehicles sold during the period.
# 4. `GDP`: The per capita GDP value in USD.
# 5. `unemployment_rate`: The monthly unemployment rate.
# 6. `Consumer_Confidence`: A synthetic index representing consumer confidence, which can impact consumer spending and automobile purchases.
# 7. `Seasonality_Weight`: The weight representing the seasonality effect on automobile sales during the period. This variable represents the seasonal effect on automobile sales for a given month. In the automobile industry, sales often fluctuate throughout the year due to seasonal patterns—for example, sales may increase during the festive season or year-end promotions, and decrease during off-peak months like post-holiday winter periods.
# A value greater than 1 indicates higher-than-average sales expected for that month due to seasonal trends (e.g., holiday season or new model launches).
# A value less than 1 suggests lower-than-average sales due to seasonal slowdowns.
# A value around 1 means the season has neutral or average effect on sales.
# 8. `Price`: The average vehicle price during the period.
# 9. `Advertising_Expenditure`: The advertising expenditure of the company.
# 10. `Vehicle_Type`: The type of vehicles sold; Supperminicar, Smallfamiliycar,                 Mediumfamilycar, Executivecar, Sports.
# 11. `Competition`: The measure of competition in the market, such as the number of competitors or market share of major manufacturers.
# 12. `Month`: Month of the observation extracted from Date..
# 13. `Year`: Year of the observation extracted from Date.

# ## Requirements to create the expected Dashboard
# 
# You will be creating two dropdown menus:
# 
# - The first dropdown allows selection of the report type (Yearly Statistics or Recession Period Statistics).
# - The second dropdown is for selecting the year. This should be enabled only when the user selects `Yearly Statistics Report` and will be disabled if `Recession Period Statistics` is selected.
# - Each dropdown will be placed within a separate division. You can refer to this [link](https://dash.plotly.com/dash-core-components/dropdown) for understanding the concept of dropdowns in plotly dash.
# - **App Layout**: This define the layout of the app, including titles, dropdown menus, and containers for displaying output.
#     - **Callback functions for Interactivity**:
#         - **Update Input Container**:
# 
#           Here we define a callback function to update the input container based on the selected statistics.
# 
#           _**The purpose of this function is to control the state (enabled or disabled) of the year dropdown based on the user's selection of the report type.**_
# 
#           Specifically:
# 
#           - Enabled (returns True) when __`Yearly Statistics`__ is selected, allowing the user to choose a year.
#           - Disabled (returns False) when __`Recession Period Statistics`__ is selected, preventing the user from selecting a year because it is irrelevant in the context of recession statistics.
#     
#     - **Callback for Plotting**:
# 
#       Here we define a callback functions to update the output container based on selected statistics and year, creating various plots for the dashboard.
# 
#       The four plots have to be displayed in 2 rows, 2 column representation
# 
# _**NOTE**_: For every task, you will required to save the screenshot/image, which you will be asked to submit for evaluation at the Final Submission stage.

# ## Importing Required Libraries

# In[1]:


# Import Primary Modules
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from dash import Dash, dcc, html
from dash.dependencies import Input, Output


# ## Importing Data

# In[2]:


df = pd.read_csv(
    "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/d51iMGfp_t0QpO30Lym-dw/automobile-sales.csv"
)
df.head()


# In[3]:


df.describe()


# In[4]:


df.shape


# In[5]:


df.info()


# ## Tasks to be performed

# ### TASK 2.1: Create a Dash application and give it a meaningful title

# In[6]:


app = Dash(__name__)


# In[7]:


app.layout = html.Div(
    children=(
        [
            html.H1(
                "Automobile Sales Statistics Dashboard",
                style={"textAlign": "center", "color": "#503D36", "font-size": 26},
            ),
        ]
    )
)


# ### TASK 2.2: Add drop-down menus to your dashboard with appropriate titles and options

# #### Select Report-type Dropdown
# Create a dropdown menu and add two Report options to it.
# 
# #### Select Year Dropdown
# Create a dropdown menu for selecting the YEAR options to it.

# In[8]:


app.layout = html.Div(
    children=(
        [
            html.H1(
                "Automobile Sales Statistics Dashboard",
                style={"textAlign": "center", "color": "#503D36", "font-size": 26},
            ),
            dcc.Dropdown(
                id="dropdown-statistics",
                options=[
                    {"label": "Yearly Statistics", "value": "Yearly Statistics"},
                    {
                        "label": "Recession Period Statistics",
                        "value": "Recession Period Statistics",
                    },
                ],
                placeholder="Select a report type",
                style={
                    "width": "80%",
                    "padding": "3px",
                    "fontSize": 20,
                    "textAlignLast": "center",
                },
            ),
            dcc.Dropdown(
                id="select-year",
                options=[{"label": i, "value": i} for i in range(1980, 2024, 1)],
                placeholder="Select year",
                style={
                    "width": "80%",
                    "padding": "3px",
                    "fontSize": 20,
                    "textAlignLast": "center",
                },
            ),
        ]
    )
)


# ### TASK 2.3: Add a division for output display with appropriate id and classname property

# In[9]:


app.layout = html.Div(
    children=(
        [
            html.H1(
                "Automobile Sales Statistics Dashboard",
                style={"textAlign": "center", "color": "#503D36", "font-size": 26},
            ),
            dcc.Dropdown(
                id="dropdown-statistics",
                options=[
                    {"label": "Yearly Statistics", "value": "Yearly Statistics"},
                    {
                        "label": "Recession Period Statistics",
                        "value": "Recession Period Statistics",
                    },
                ],
                placeholder="Select a report type",
                style={
                    "width": "80%",
                    "padding": "3px",
                    "fontSize": 20,
                    "textAlignLast": "center",
                },
            ),
            dcc.Dropdown(
                id="select-year",
                options=[{"label": i, "value": i} for i in range(1980, 2024, 1)],
                placeholder="Select year",
                style={
                    "width": "80%",
                    "padding": "3px",
                    "fontSize": 20,
                    "textAlignLast": "center",
                },
            ),

            html.Div(
                [
                    html.Div(
                        id="output-container",
                        className="chart-grid",
                        style={"display": "flex"},
                    )
                ]
            )
        ]
    )
)


# ### TASK 2.4: Creating Callbacks; Define the callback function to update the input container based on the selected statistics and the output container

# In[22]:


app.layout = html.Div(
    children=(
        [
            html.H1(
                "Automobile Sales Statistics Dashboard",
                style={"textAlign": "center", "color": "#503D36", "font-size": 26},
            ),
            dcc.Dropdown(
                id="dropdown-statistics",
                options=[
                    {"label": "Yearly Statistics", "value": "Yearly Statistics"},
                    {
                        "label": "Recession Period Statistics",
                        "value": "Recession Period Statistics",
                    },
                ],
                placeholder="Select a report type",
                style={
                    "width": "80%",
                    "padding": "3px",
                    "fontSize": 20,
                    "textAlignLast": "center",
                },
            ),
            dcc.Dropdown(
                id="select-year",
                options=[{"label": i, "value": i} for i in range(1980, 2024, 1)],
                placeholder="Select year",
                style={
                    "width": "80%",
                    "padding": "3px",
                    "fontSize": 20,
                    "textAlignLast": "center",
                },
            ),

            html.Div(
                [
                    html.Div(
                        id="output-container",
                        className="chart-grid",
                        style={"display": "flex"},
                    )
                ]
            )
        ]
    )
)

@app.callback(
    Output(component_id="select-year", component_property="disabled"),
    Input(component_id="dropdown-statistics", component_property="value")
)

def update_input_container(report_type):
    if report_type == "Yearly Statistics":
        return False
    else:
        return True

@app.callback(
    Output(component_id="output-container", component_property="children"),
    [
        Input(component_id="dropdown-statistics", component_property="value"),
        Input(component_id="select-year", component_property="value"),
    ]
)

def update_output_container(report_type, input_year):
    if report_type == "Recession Period Statistics":
        # Filter the data for recession periods
        recession_data = df[df["Recession"] == 1]



# ### TASK 2.5: Create and display graphs for Recession Report Statistics

# In[58]:


app.layout = html.Div(
    children=(
        [
            html.H1(
                "Automobile Sales Statistics Dashboard",
                style={"textAlign": "center", "color": "#503D36", "font-size": 26},
            ),
            dcc.Dropdown(
                id="dropdown-statistics",
                options=[
                    {"label": "Yearly Statistics", "value": "Yearly Statistics"},
                    {
                        "label": "Recession Period Statistics",
                        "value": "Recession Period Statistics",
                    },
                ],
                placeholder="Select a report type",
                style={
                    "width": "80%",
                    "padding": "3px",
                    "fontSize": 20,
                    "textAlignLast": "center",
                },
            ),
            dcc.Dropdown(
                id="select-year",
                options=[{"label": i, "value": i} for i in range(1980, 2024, 1)],
                placeholder="Select year",
                style={
                    "width": "80%",
                    "padding": "3px",
                    "fontSize": 20,
                    "textAlignLast": "center",
                },
            ),

            html.Div(
                [
                    html.Div(
                        id="output-container",
                        className="chart-grid",
                        style={"display": "flex", "flexDirection": "column"},
                    )
                ]
            )
        ]
    )
)

@app.callback(
    Output(component_id="select-year", component_property="disabled"),
    Input(component_id="dropdown-statistics", component_property="value")
)

def update_input_container(report_type):
    if report_type == "Yearly Statistics":
        return False
    else:
        return True

@app.callback(
    Output(component_id="output-container", component_property="children"),
    [
        Input(component_id="dropdown-statistics", component_property="value"),
        Input(component_id="select-year", component_property="value"),
    ]
)

def update_output_container(selected_statistics, input_year):
    if selected_statistics == "Recession Period Statistics":
        # Filter the data for recession periods
        recession_data = df[df["Recession"] == 1]

        # Plot 1 Automobile sales fluctuate over Recession Period (year wise) using line chart
        # grouping data for plotting
        yearly_rec = recession_data.groupby("Year")["Automobile_Sales"].mean().reset_index()
        # Plotting the line graph
        R_chart1 = dcc.Graph(
            figure=px.line(yearly_rec, x="Year", y="Automobile_Sales", title="Automobiles Sales in Recession Period")
        )

        # Plot 2 Calculate the average number of vehicles sold by vehicle type and represent as a Bar
        # use groupby to create relevant data for plotting
        average_sales = recession_data.groupby("Vehicle_Type")["Automobile_Sales"].mean().reset_index()
        # Plotting the bar graph
        R_chart2 = dcc.Graph(
            figure=px.bar(average_sales, x="Vehicle_Type", y="Automobile_Sales", title="Average Number of Vehicles Sold by Vehicle Type in Recession Period")
        )

        # Plot 3 : Pie chart for total expenditure share by vehicle type during recessions
        # grouping data for plotting
        exp_rec = recession_data.groupby("Vehicle_Type")["Advertising_Expenditure"].sum().reset_index()
        # Plotting the pie graph
        R_chart3 = dcc.Graph(
            figure=px.pie(exp_rec, names="Vehicle_Type", values="Advertising_Expenditure", title="Total Expenditure Share by Vehicle Type during Recession")
        )

        # Plot 4 Develop a Bar chart for the effect of unemployment rate on vehicle type and sales
        # grouping data for plotting
        unemp_data = recession_data.groupby(["unemployment_rate", "Vehicle_Type"])["Automobile_Sales"].mean().reset_index()
        R_chart4 = dcc.Graph(
            figure=px.bar(unemp_data, x="unemployment_rate", y="Automobile_Sales", color="Vehicle_Type",
                         labels={"unemployment_rate": "Unemployment Rate", "Automobile_Sales": "Average of Automobile Sales"},
                         title="Effect of Unemployment Rate on Vehicle Type and Sales")
        )

        return [
            html.Div(className="chart-item", children=[html.Div(children=R_chart1), html.Div(children=R_chart2)], style={"display": "flex"}),
            html.Div(className="chart-item", children=[html.Div(children=R_chart3), html.Div(children=R_chart4)], style={"display": "flex"}),
        ]

    # Yearly Statistic Report Plots 
    # Check for Yearly Statistics.
    elif(input_year, selected_statistics == "Yearly Statistics"):
        yearly_data = df[df["Year"] == input_year]


# ### TASK 2.6: Create and display graphs for Yearly Report Statistics

# In[71]:


app.layout = html.Div(
    children=(
        [
            html.H1(
                "Automobile Sales Statistics Dashboard",
                style={"textAlign": "center", "color": "#503D36", "font-size": 26},
            ),
            dcc.Dropdown(
                id="dropdown-statistics",
                options=[
                    {"label": "Yearly Statistics", "value": "Yearly Statistics"},
                    {
                        "label": "Recession Period Statistics",
                        "value": "Recession Period Statistics",
                    },
                ],
                placeholder="Select a report type",
                style={
                    "width": "80%",
                    "padding": "3px",
                    "fontSize": 20,
                    "textAlignLast": "center",
                },
            ),
            dcc.Dropdown(
                id="select-year",
                options=[{"label": i, "value": i} for i in range(1980, 2024, 1)],
                placeholder="Select year",
                style={
                    "width": "80%",
                    "padding": "3px",
                    "fontSize": 20,
                    "textAlignLast": "center",
                },
            ),

            html.Div(
                [
                    html.Div(
                        id="output-container",
                        className="chart-grid",
                        style={"display": "flex", "flexDirection": "column"},
                    )
                ]
            )
        ]
    )
)

@app.callback(
    Output(component_id="select-year", component_property="disabled"),
    Input(component_id="dropdown-statistics", component_property="value")
)

def update_input_container(report_type):
    if report_type == "Yearly Statistics":
        return False
    else:
        return True

@app.callback(
    Output(component_id="output-container", component_property="children"),
    [
        Input(component_id="dropdown-statistics", component_property="value"),
        Input(component_id="select-year", component_property="value"),
    ]
)

def update_output_container(selected_statistics, input_year):
    if selected_statistics == "Recession Period Statistics":
        # Filter the data for recession periods
        recession_data = df[df["Recession"] == 1]

        # Plot 1 Automobile sales fluctuate over Recession Period (year wise) using line chart
        # grouping data for plotting
        yearly_rec = recession_data.groupby("Year")["Automobile_Sales"].mean().reset_index()
        # Plotting the line graph
        R_chart1 = dcc.Graph(
            figure=px.line(yearly_rec, x="Year", y="Automobiles_Sales", title="Automobiles Sales in Recession Period")
        )

        # Plot 2 Calculate the average number of vehicles sold by vehicle type and represent as a Bar
        # use groupby to create relevant data for plotting
        average_sales = recession_data.groupby("Vehicle_Type")["Automobile_Sales"].mean().reset_index()
        # Plotting the bar graph
        R_chart2 = dcc.Graph(
            figure=px.bar(average_sales, x="Vehicle_Type", y="Automobile_Sales", title="Average Number of Vehicles Sold by Vehicle Type in Recession Period")
        )

        # Plot 3 : Pie chart for total expenditure share by vehicle type during recessions
        # grouping data for plotting
        exp_rec = recession_data.groupby("Vehicle_Type")["Advertising_Expenditure"].sum().reset_index()
        # Plotting the pie graph
        R_chart3 = dcc.Graph(
            figure=px.pie(exp_rec, names="Vehicle_Type", values="Advertising_Expenditure", title="Total Expenditure Share by Vehicle Type during Recession")
        )

        # Plot 4 Develop a Bar chart for the effect of unemployment rate on vehicle type and sales
        # grouping data for plotting
        unemp_data = recession_data.groupby(["unemployment_rate", "Vehicle_Type"])["Automobile_Sales"].mean().reset_index()
        R_chart4 = dcc.Graph(
            figure=px.bar(unemp_data, x="unemployment_rate", y="Automobile_Sales", color="Vehicle_Type",
                         labels={"unemployment_rate": "Unemployment Rate", "Automobile_Sales": "Average of Automobile Sales"},
                         title="Effect of Unemployment Rate on Vehicle Type and Sales")
        )

        return [
            html.Div(className="chart-item", children=[html.Div(children=R_chart1), html.Div(children=R_chart2)], style={"display": "flex"}),
            html.Div(className="chart-item", children=[html.Div(children=R_chart2), html.Div(children=R_chart3)], style={"display": "flex"}),
        ]

    # Yearly Statistic Report Plots 
    # Check for Yearly Statistics.
    elif(input_year and selected_statistics == "Yearly Statistics"):
        yearly_data = df[df["Year"] == input_year]

        # Plot 1 :Yearly Automobile sales using line chart for the whole period.
        year_sales = df.groupby("Year")["Automobile_Sales"].mean().reset_index()
        Y_chart1 = dcc.Graph(
            figure=px.line(year_sales, x="Year", y="Automobile_Sales", title="Yearly Automobile Sales for the Whole Period")
        )

        # Plot 2 :Total Monthly Automobile sales using line chart.
        month_sales = yearly_data.groupby("Month")["Automobile_Sales"].mean().reset_index()
        Y_chart2 = dcc.Graph(
            figure=px.line(month_sales, x="Month", y="Automobile_Sales", title=f"Total Monthly Automobile Sales in the year {input_year}")
        )

        # Plot 3: bar chart for average number of vehicles sold during the given year
        avg_vdata = yearly_data.groupby("Vehicle_Type")["Automobile_Sales"].mean().reset_index()
        Y_chart3 = dcc.Graph(
            figure=px.bar(avg_vdata, x="Vehicle_Type", y="Automobile_Sales", title=f"Average Vehicles Sold by Vehicle Type in the year {input_year}")
        )

        # Plot 4: Total Advertisement Expenditure for each vehicle using pie chart
        exp_data = yearly_data.groupby("Vehicle_Type")["Advertising_Expenditure"].sum().reset_index()
        Y_chart4 = dcc.Graph(
            figure=px.pie(exp_data, names="Vehicle_Type", values="Advertising_Expenditure",
                          title="Total Advertisment Expenditure for Each Vehicle in year {}".format(input_year))
        )

        return [
            html.Div(className="chart-item", children=[html.Div(children=Y_chart1), html.Div(children=Y_chart2)], style={"display": "flex"}),
            html.Div(className="chart-item", children=[html.Div(children=Y_chart3), html.Div(children=Y_chart4)], style={"display": "flex"}),
        ]



# In[72]:


if __name__ == "__main__":
    app.run()

