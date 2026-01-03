## Virtual Environment in python
A virtual environment (venv) is like a separate box for each Python project.
----
Inside that box:
* You install only the packages your project needs
* It does not affect other projects
* Other projects do not affect it
----
## Why  do we need Virtual environment
 We need virtual environment as different python project may need different version of the same library.
 example:
 * project A - uses Django 4.2
 * project B - uses Django 5.0

 If we install both gobally ,they conflict or collision may occur between different version

- # With virtual environment
Project A can have its own envuiornment with django 4.2 and Project B can have its own environment with django 5.0

By this there wont be any conflict

## How to create and use virtual Environments
 * Go inside the project directory where you want to create virtual environment 
 * Now , run the code
 ```bash 
 python -m venv myenv
 ```
 This will create a new folder inside your project 
 ![alt text](image.png)
 The folder structure look like this:
 ``` vbnet 
 myenv/
 |-- Scripts/ 
 |-- Include/
 |-- Lib/
 |--pyvenv.cfg
 ```
 * Scripts/ -> executables to active the environment
 * Lib/ ->where installed packages will go
 * pyenv.cfg -> configuration file for this enviorment
 # To run the virtual environment 
 ``` bash 
 myenv\Scripts\activate
 ```
 You will see (myenv) at the start of the terminal line
![alt text](image-1.png)

## Installing some packages inside the virtual environment
```bash
 pip install requests
 ```
![alt text](image-2.png)

```bash
pip install flask
```
![alt text](image-3.png)

These packages in Lib file is seen as:
![alt text](image-4.png)


## Deactivate the virtual environment
To exit the virtual enviornment by runnin g the following code:
``` bash
deactivate
```