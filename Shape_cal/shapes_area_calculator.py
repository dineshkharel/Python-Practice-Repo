from calculation_logic import circle
from calculation_logic import square
from calculation_logic import triangle
from calculation_logic import rectangle
re_enter = True
while re_enter:

    print("Choose the shape  area you want to calculate:")
    print("1.Circle")
    print("2.Rectangle")
    print("3.Triangle")
    print("4.Square")
    choice = int(input("Enter your choice(1-4):"))
    if(choice==1):
        radius= float(input("Enter the radius of the circle:"))
        print(f"The area of circle is {circle.circle_Area(radius)}")
        print("Do you want to calculate more areas?(Y/N)")
        continue_choice=input("Enter your choice:")
        if(continue_choice=="Y" or continue_choice=="y"):
            re_enter=True
        else:
            re_enter= False

    elif(choice==2):
        length= float(input("Enter the length of the rectangle:"))
        width= float(input("Enter the width of the rectangle:"))
        print(f"The area of rectangle is {rectangle.rec_area(length,width)}")
        print("Do you want to calculate more areas?(Y/N)")
        continue_choice=input("Enter your choice:")
        if(continue_choice=="Y" or continue_choice=="y"):
            re_enter=True
        else:
            re_enter= False

    elif(choice==3):
        height= float(input("Enter the height of the triangle:"))
        breadth= float(input("Enter the breadth of the triangle: "))
        print(f"The area of rectangle is {triangle.tri_area(height,breadth)}")
        print("Do you want to calculate more areas?(Y/N)")
        continue_choice=input("Enter your choice:")
        if(continue_choice=="Y" or continue_choice=="y"):
            re_enter=True
        else:
            re_enter= False

    elif(choice==4):
        slength= float(input("Enter the length of the square:"))
        print(f"The area of rectangle is {square.sq_area(slength)}")
        print("Do you want to calculate more areas?(Y/N)")
        continue_choice=input("Enter your choice:")
        if(continue_choice=="Y" or continue_choice=="y"):
            re_enter=True
        else:
            re_enter= False

    else:
        print("Invalid Choice!Re-enter your choice:")
        re_enter=True


