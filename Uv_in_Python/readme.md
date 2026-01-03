# Uv in Python 
 UV is a modern, ultra-fast Python package manager and environment manager.

# Why Uv in python?
- Much faster than pip for installing packages
- Handles virtual environments,packages installation, syncing and running scripts
- Ensures the same package versions across the project

## How to install UV
To install Uv run the command in powershell as
``` bash
pip install uv
```

![alt text](image.png)

## Create a virtual enviornment in uv
``` bash
uv env Enviornment_name 
```

![alt text](image-1.png)

## Activate virtual Environment
``` bash
Enviornment_name\Scripts\activate
```

![alt text](image-2.png)

## Install packages 
``` bash
uv pip install pandas
uv pip install requests
```

![alt text](image-3.png)


![alt text](image-4.png)

## Save installed packages
``` bash
uv pip freeze > requirements.txt
```

![alt text](image-5.png)

This command will create requirement.txt file which includes the list of all the python packages your project depends on, along with their exact version

![alt text](image-6.png)

## Install packages from requirements.txt
``` bash
uv pip sync requirements.txt
```
This command will all the packages listed in the requirements.txt

![alt text](image-7.png)