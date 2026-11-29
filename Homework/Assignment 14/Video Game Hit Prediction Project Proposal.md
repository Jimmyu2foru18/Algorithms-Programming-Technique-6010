# Video Game Publishers and Million-Plus Sellers Per Year

James McGuigan

SUNY College at Old Westbury, Old Westbury, New York, USA

Project Proposal • December 3, 2026

Project Proposal:

I want to see if Random Forest and XGBoost use pre-release metadata to predict which video game publishers produce the most million-plus sellers per year. I also want to compare how well these two tree-based ensemble models predict whether a game reaches at least 1.0 million global sales, using only information available before the game is released.

For the setup, I'm planning to use vgsales.csv covering the years 1980 to 2020. I set hit_game to 1 when Global_Sales is at least 1.0 million and 0 otherwise. Once the target is set, I will drop all sales and rank columns so the model cannot see the answer. I hold out an untouched test set with a stratified split and run stratified cross-validation on the remaining games. Inside each training fold, I run imputation and encoding to prevent data leakage, and I skip feature scaling for tree models.

Starting Goals:

Clean the vgsales.csv file—remove duplicates and drop any rows with missing Year or Publisher values, then drop all columns that could cause data leakage.

Create pre-release features such as release decade, console generation across platforms, and publisher and genre categories during training folds only.

Tune Random Forest and XGBoost models using stratified cross-validation comparing balanced class weights for handling class imbalance.

Evaluate the models using accuracy, precision, recall, and F1 score.

Group test set predictions by Publisher and Year to rank which publishers produce the most million-plus sellers per year.

The study uses the vgsales.csv dataset, which contains records and attributes spanning years 1980 to 2020. The target variable assigns a hit_game label when Global_Sales reaches the threshold and leaves it negative otherwise. This label separates the dataset into hits and non-hits. Because Global_Sales comes from sales columns, the workflow removes all sales and rank columns after setting the target. A stratified split holds out a test set of games that remains untouched throughout training. The remaining games enter stratified fold validation. The workflow applies imputation and encoding within each training fold to prevent data leakage. The tree models will be used to skip feature scaling.

Process of Analysis:

Clean and Sanitize Dataset: Remove duplicates from vgsales.csv. Handle missing values by dropping rows with unknown Year or missing Publisher. Drop all columns that could leak information, including Rank, Name, and all sales columns.

Engineer Pre-Release Features: Create a release decade (1980s, 1990s). Identify console generation based on platforms. Use Publisher, Platform, Year, and Genre as pre-release features known before a game comes out.

Train and Benchmark Classifiers: Use two algorithms: Random Forest and XGBoost. Apply stratified cross-validation and compare models using balanced class weights for handling class imbalance.

Evaluate and Analyze: Compare models using accuracy, precision, recall, and F1 score. Group test set predictions by Publisher and Year to see which publishers produce the most million-plus sellers per year. Create visualizations showing top publishers by total hits, hit rate by genre, hits per year, and publisher-by-year hit rate heatmaps.

Data Inspection: Check the dataset size, column types, number of categories and sample entries.

Leakage and Hygiene Control: Remove duplicates. Drop Year values that are missing. Handle missing Publisher values by dropping those rows. Make sure all post-release sales and rank columns are removed.

Exploratory Data Analysis: Look at the class balance of games that are hits. Check hit rates across genres, platforms, and publishers then examine distributions of features and correlation matrices.

Expected Outcomes:

Both Random Forest and XGBoost are expected to show predictive power for whether a game will be a million-plus seller. They should capture relationships between publisher size, console generation, game genre, and release year. One model may perform better than the other overall, though this will be tested rather than assumed. Since the metadata does not include game quality or marketing spend there will be some variance with this. The publisher-by-year analysis will show which publishers produce the most hits per year based on actual test-set outcomes.
