import pyautogui
import cv2
import numpy as np
import pygetwindow as gw

from coordinate import Point, TemplateCoordinates


#найти окно по части имени
def find_window_by_name_part(title):
    windows = gw.getAllWindows()
    for window in windows:
        if title in window.title:
            search_result = True
            result_window = window
            break
    else:
        search_result = False
        result_window = None

    return result_window,search_result




#активировать окно
def focus_on_window(window):
    if window.isMinimized:
        window.restore()
        window.maximize()
            # Переместить окно на передний план
    window.activate()


# расчет координат окна
def get_window_area_coordinates(window):
    
    top_left = Point(window.left, 
                     window.top)
        
    top_right = Point(window.left + window.width, 
                      window.top)
        
    bottom_left = Point(window.left, 
                        window.top + window.height)
        
    bottom_right = Point(window.left + window.width, 
                         window.top + window.height)
        
    center = Point(window.left + window.width // 2, 
                   window.top + window.height // 2)
        
    mid_top = Point(window.left + window.width // 2, 
                    window.top)
        
    mid_bottom = Point(window.left + window.width // 2, 
                       window.top + window.height)
        
    mid_left = Point(window.left, 
                     window.top + window.height // 2)
        
    mid_right = Point(window.left + window.width, 
                      window.top + window.height // 2)

    return TemplateCoordinates(center=center, 
                               top_left=top_left, 
                               top_right=top_right, 
                               bottom_left=bottom_left, 
                               bottom_right=bottom_right, 
                               mid_top=mid_top, 
                               mid_bottom=mid_bottom, 
                               mid_left=mid_left, 
                               mid_right=mid_right)


    

def refresh_area_image(area:TemplateCoordinates):

    screenshot_image = np.array(pyautogui.screenshot())

    area_image =  screenshot_image[area.top_left.y : area.bottom_right.y, 
                                   area.top_left.x : area.bottom_right.x]    
    
    return area_image
    



    
#отрисовка найденного фрагмента на скриншоте
def contour_template_on_screenshot(template_coord:TemplateCoordinates):
    screenshot = np.array(pyautogui.screenshot())
    # Отрисовать прямоугольник на скриншоте по полученным координатам
    cv2.rectangle(screenshot, (template_coord.top_left.x, template_coord.top_left.y), (template_coord.bottom_right.x, template_coord.bottom_right.y), (255,0,0), 2)
     # Display the screenshot with bounding boxes 
    cv2.imshow('Detection', screenshot)
    cv2.waitKey(0)
    cv2.destroyAllWindows()





#поиск шаблона на скриншоте
def find_template_on_screen(path_to_image):

    # Сделать скриншот всего экрана
    screenshot = pyautogui.screenshot()
    screenshot = np.array(screenshot)

    # Загрузить изображение части экрана, которую нужно найти
    template = cv2.imread(path_to_image)

    result_coordinates,recognition_result = find_template_on_image(screenshot,template)

    return result_coordinates, recognition_result




#поиск шаблона на изображении (по массивам)
def find_template_on_image(source_image, template_image):
 
    # Преобразовать изображения в оттенки серого
    source_image_gray = cv2.cvtColor(source_image, cv2.COLOR_BGR2GRAY)
    template_image_gray = cv2.cvtColor(template_image, cv2.COLOR_BGR2GRAY)


    # Использовать метод сопоставления шаблонов OpenCV
    res = cv2.matchTemplate(source_image_gray, template_image_gray, cv2.TM_CCOEFF_NORMED)
    threshold = 0.8
    loc = np.where(res >= threshold)
    h, w = template_image_gray.shape


    if len(loc[0]>0):
        for pt in zip(*loc[::-1]):

            center = Point(x=pt[0] + w // 2, 
                           y=pt[1] + h // 2)
            
            top_left = Point(x=pt[0], 
                             y=pt[1])
            
            top_right = Point(x=pt[0] + w, 
                              y=pt[1])
            
            bottom_left = Point(x=pt[0], 
                                y=pt[1] + h)
            
            bottom_right = Point(x=pt[0] + w, 
                                 y=pt[1] + h)

            mid_top = Point(x=pt[0] + w // 2, 
                            y=pt[1])
            
            mid_bottom = Point(x=pt[0] + w // 2, 
                               y=pt[1] + h)
            
            mid_left = Point(x=pt[0], 
                             y=pt[1] + h // 2)
            
            mid_right = Point(x=pt[0] + w, 
                              y=pt[1] + h // 2)

            #в случае успеха возвращаем флаг успеха и координаты
            recognition_result = True

            result_coordinates = TemplateCoordinates(center=center, 
                                                     top_left=top_left, 
                                                     top_right=top_right, 
                                                     bottom_left=bottom_left, 
                                                     bottom_right=bottom_right, 
                                                     mid_top=mid_top, 
                                                     mid_bottom=mid_bottom, 
                                                     mid_left=mid_left, 
                                                     mid_right=mid_right)
    else:
        #в случае ошибки возвращаем флаг провала и нулевые координаты
        recognition_result = False
        
        result_coordinates = None
        
    return result_coordinates, recognition_result


