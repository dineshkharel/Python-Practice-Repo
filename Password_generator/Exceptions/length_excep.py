class LengthException(Exception):
       
    def __str__(self):
        return f"The minimum length for the password should be greater than or equal to 8."