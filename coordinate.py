
from collections import namedtuple

Point = namedtuple('Point', ['x', 'y'])
TemplateCoordinates = namedtuple('TemplateCoordinates', ['center', 'top_left', 'top_right', 'bottom_left', 'bottom_right', 'mid_top', 'mid_bottom', 'mid_left', 'mid_right'])

#преобразование координат в экранные
def convert_to_screen_coordinates(coord_in_screen_system:TemplateCoordinates,coord_in_local_system:TemplateCoordinates)->TemplateCoordinates:

    local_x_size = coord_in_local_system.top_right.x - coord_in_local_system.top_left.x
    local_y_size = coord_in_local_system.bottom_left.y - coord_in_local_system.top_left.y 



    result_top_left_x = coord_in_screen_system.top_left.x + coord_in_local_system.top_left.x
    result_top_left_y = coord_in_screen_system.top_left.y + coord_in_local_system.top_left.y
    
    result_top_left = Point(x = result_top_left_x,
                            y = result_top_left_y)
    
    result_bottom_left = Point(x = result_top_left_x,
                               y = result_top_left_y + local_y_size)

    result_top_right = Point(x = result_top_left_x + local_x_size,
                             y = result_top_left_y)
    
    result_bottom_right = Point(x = result_top_left_x + local_x_size,
                                y = result_top_left_y + local_y_size)

    result_center = Point(x = result_top_left_x + local_x_size // 2,
                          y = result_top_left_y + local_y_size // 2)
    
    result_mid_top = Point(x = result_top_left_x + local_x_size // 2,
                           y = result_top_left_y)
    
    result_mid_bottom = Point(x = result_top_left_x + local_x_size // 2,
                              y = result_top_left_y + local_y_size)
    
    result_mid_left = Point(x = result_top_left_x,
                            y = result_top_left_y + local_y_size // 2)
    
    result_mid_right = Point(x = result_top_left_x + local_x_size,
                             y = result_top_left_y + local_y_size // 2)
                            
                               
    return TemplateCoordinates(top_left=result_top_left, 
                               top_right=result_top_right,
                               bottom_left=result_bottom_left,
                               bottom_right=result_bottom_right,
                               center=result_center,
                               mid_top=result_mid_top,
                               mid_bottom=result_mid_bottom,
                               mid_left=result_mid_left,
                               mid_right=result_mid_right)


def find_midpoint_between_areas(area1: TemplateCoordinates, area2: TemplateCoordinates) -> Point:
    
    # Вычисление средней точки между центрами двух областей
    midpoint_x = (area1.center.x + area2.center.x) // 2
    midpoint_y = (area1.center.y + area2.center.y) // 2

    # Возвращение средней точки в виде Point
    return Point(midpoint_x, midpoint_y)


def build_area_from_points(point1: Point, point2: Point) -> TemplateCoordinates:
    
    # Вычисление координат центра, угловых точек и серединных точек каждой из сторон области
    center = Point(x = (point1.x + point2.x) // 2, 
                   y = (point1.y + point2.y) // 2)
    
    top_left = Point(x=min(point1.x, point2.x), 
                     y=min(point1.y, point2.y))

    top_right = Point(x=max(point1.x, point2.x), 
                      y=min(point1.y, point2.y))
    
    bottom_left = Point(x=min(point1.x, point2.x), 
                        y=max(point1.y, point2.y))
    
    bottom_right = Point(x=max(point1.x, point2.x), 
                         y=max(point1.y, point2.y))
    
    mid_top = Point(x=center.x, 
                    y=top_left.y)

    mid_bottom = Point(x=center.x, 
                       y=bottom_left.y)
    
    mid_left = Point(x=top_left.x, 
                     y=center.y)
    
    mid_right = Point(x=top_right.x, 
                      y=center.y)

    # Возвращение координат области в виде TemplateCoordinates
    return TemplateCoordinates(center=center, 
                               top_left=top_left, 
                               top_right=top_right, 
                               bottom_left=bottom_left, 
                               bottom_right=bottom_right, 
                               mid_top=mid_top, 
                               mid_bottom=mid_bottom, 
                               mid_left=mid_left, 
                               mid_right=mid_right)