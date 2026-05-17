This repo will have codes related to pyspark etl testing and general pyspark programming.



FOLLWO THIS TO SETUP A FRESH ENV FOR PYSPARK IN WINDOWS; 


CHECK WINGET IS INSTALLED IN WINDOWS
winget --version 


1. WINGET INSTALL PYTHON 
winget install -e --id Python.Python.3.11 --accept-source-agreements --accept-package-agreements

2. WINGET INSTALL JAVAwinget install -e --id Microsoft.OpenJDK.17 --accept-source-agreements --accept-package-agreements

3. THEN OPEN TERMINAL IN THE IDE I USE ANTIGRAVITY
and set this  
Set-ExecutionPolicy Unrestricted -Scope Process -Force

4. create a virtual python env
python -m venv .venv
.venv\Scripts\activate

4. IN THE SAME TERMINAL 
Install pyspark and other required packages
pip install pyspark 
