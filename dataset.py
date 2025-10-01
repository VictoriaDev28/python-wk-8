import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

# Load file
metadata = pd.read_csv('all_sources_metadata_2020-03-13.csv')
print(metadata)

# Showing first rows
print(metadata.head())


# Display columns Info
# print(list(metadata.columns))
for i, col in enumerate(metadata.columns):
    non_null = metadata[col].notna().sum()
    print(f"{i+1:2d}.{col:<25} | Non-null: {non_null:>6,} ({non_null/len(metadata)*100:5.1f}%)")



# Showing datatype of each columns 
print(metadata.info())



# Basic statistic for numeric columns
print(metadata.describe())



# Checking missing Values
missing_values = pd.isnull('all_sources_metadata_2020-03-13.csv')
print(missing_values)


# Converting date column (publish_time) to datetime format and extract year from publish date
metadata['publish_time'] = pd.to_datetime(metadata['publish_time'], errors='coerce')
metadata['publish_year'] = metadata['publish_time'].dt.year
print(f"Years Extracted: \n{metadata['publish_year'].head(10)}\n")



# Count paper by publication year
count_papers = metadata['source_x'].value_counts()
print(count_papers)



# Top Journal publishing covid-19 research
top_journals = metadata['journal'].value_counts().head(10)
print(f"Top Journals: {top_journals}")


#### Visualization ####

# Graph: Number of publication over time
publication = plt.plot(metadata['journal'],metadata['publish_year'])
plt.ylabel('Year')
plt.xlabel('Journal')
plt.title('Number Of Publication')
plt.show()



# Graph: Top journal graph
top_journals = metadata['journal'].plot(kind = 'barh')
plt.title('Top publishing Journals')
plt.xlabel('Number of publications')
plt.show()



# Graph: Distribution of papers by source
count_papers = metadata['source_x'].plot(kind='bar' )
plt.title("Distribution by Source")
plt.show()



#### Streamlit app ###

st.title("Cord-19 Data Explorer")

st.line_chart(publication)
st.bar_chart(top_journals)
st.bar_chart(count_papers)
