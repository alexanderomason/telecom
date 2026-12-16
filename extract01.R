
library(tidycensus)

library(dplyr)
library(readxl)
library(janitor)
# 1. Read the first sheet of an Excel file
zips <- read_excel("./SparkZipz.xlsx") %>% clean_names()

acs5_vars <- load_variables(year = 2023, dataset = "acs5", cache = TRUE)

# 2. Browse interactively in RStudio
View(acs5_vars)


# 1. Set your Census API key (only need to run install = TRUE once)
# census_api_key("YOUR_API_KEY_HERE", install = TRUE)

# 2. Extract variables by ZCTA (ZIP code)
# B03002_003 - number nonhisp white only
# B01003_001 - total population
# C15002I_011 - total female BA or higher
# C15002I_006 - total male BA or higher
# B05010_001 - ratio of income to poverty level 
# B19013_001 - median household income
vars <- c("B03002_001" , "B03002_003","C15002I_011","C15002I_006","B05010_001","B19013_001")

zip_census <- get_acs(
  geography = "zcta",
 variables = vars,
  # variables = "B19013_001", # Median household income in the past 12 months
  year = 2024,              # Uses 2019-2023 5-year ACS estimates
  survey = "acs5"
) %>% filter(GEOID %in% zips$zip_code) 

write.csv(file ='acs5_2024.csv',zip_census)

