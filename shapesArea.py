from math import pi, sqrt
shapes= ['rectangle ,''Circle','Triangle', 'Parallelogram', 'Sector','Square','Ellipse','Trapezoid']
shapes.sort()
shapes=','.join(shapes)
x=input('For which one of the shapes listed below do you want to calculated the area for ?\n %s: ' % (shapes))
if x =='Rectangle':
y,z=input ('Give th length and width of the reactangle: ').split()
y= float(y)
z= float(z)
print('The area of the rectangle is %i square unit ' %(y*z))
elif x='circle':
y=float(input('Give the radius of the circle :'))
y= (y*pi)**2
y= round(y,2)
