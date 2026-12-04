#import pygetwindow as gw
import pyautogui
import pyperclip
import keyboard

import cv2
import numpy as np
import json

from time import sleep

from coordinate import Point, TemplateCoordinates


from coordinate import (convert_to_screen_coordinates,
                        find_midpoint_between_areas,
                        build_area_from_points)

from recognition import (find_window_by_name_part,
                         focus_on_window,
                         get_window_area_coordinates,
                         find_template_on_image,
                         find_template_on_screen,
                         contour_template_on_screenshot,
                         refresh_area_image)








#открывает окно нужного трансформатора
def find_and_open_window_in_project_tree(number):

    #формируем строчку для поиска
    window_number = 400 + number
    search_text = f"{window_number} : Окно датчика тока___T{number}"


    #находим надпись "Дерево окон"
    windows_tree_header_coord, recognition_result = find_template_on_screen(r'templates_images\\windows_tree_header.JPG') 

    if not recognition_result:
        print("Не распознана надпись дерево окон")
        exit()

    windows_tree_header_shape_y = windows_tree_header_coord.bottom_left.y - windows_tree_header_coord.top_left.y

    #для попадания в строку поиска
    #создаем еще такую область ниже надписи, двойной высоты 
    new_area_point1 = Point(x = windows_tree_header_coord.bottom_left.x,
                            y = windows_tree_header_coord.bottom_left.y + 2*windows_tree_header_shape_y)

    new_area_point2 = Point(x = windows_tree_header_coord.bottom_right.x,
                            y = windows_tree_header_coord.bottom_right.y)

    search_field_coord = build_area_from_points(new_area_point1,new_area_point2)


    #переходим к полю, очищаем все что там есть
    pyautogui.moveTo(search_field_coord.center.x,
                     search_field_coord.center.y)
    pyautogui.tripleClick()
    sleep(1)
    pyautogui.press('backspace')
    pyperclip.copy(search_text)
    sleep(1)
    keyboard.press_and_release('ctrl + v')
    sleep(1)

    
    #ищем первый найденный результат и тыкаем по нему (в середину правой части прямоугольника)
    first_result_coord , recognition_result = find_template_on_screen(r'templates_images\\finded_window_icon.JPG') 


    if not recognition_result:
        print("Не распознана иконка найденного окна")
        exit()


    right_part_midpoint = Point(x=(first_result_coord.center.x + first_result_coord.top_right.x) // 2, 
                                y=first_result_coord.mid_right.y)

    pyautogui.moveTo(right_part_midpoint.x,
                     right_part_midpoint.y)
    pyautogui.doubleClick()
    sleep(1)

    #возвращаемся к полю поиска и очищаем его
    pyautogui.moveTo(search_field_coord.center.x,
                     search_field_coord.center.y)
    pyautogui.tripleClick()
    pyautogui.press('backspace')
    

    #ждем отклика программы
    sleep(1)

    #выставляем масштаб на 100 проц
    keyboard.press_and_release('ctrl + 0')
    sleep(0.5)
    #центрируем окно
    pyautogui.press('home')
    sleep(0.5)


#переименовывает заголовок окна
def rename_current_window_header(number):
    #тыкаем на заголовок окна
    window_header_coord , recognition_result = find_template_on_screen(r'templates_images\\window_header.jpg') 

    if not recognition_result:
        print("Заголовок окна не найден")
        exit()


    pyautogui.moveTo(window_header_coord.center.x, 
                     window_header_coord.center.y)
    pyautogui.doubleClick()

    sleep(1)

    #распознаем текстовое поле
    window_header_text_field_coord , recognition_result = find_template_on_screen(r'templates_images\\window_header_text_field.JPG') 

    if not recognition_result:
        print("Не распознано текстовое поле в окне редактирования заголовка")
        exit()


    #тыкаем в него и сносим существующий текст
    pyautogui.moveTo(window_header_text_field_coord.bottom_right.x, 
                     window_header_text_field_coord.bottom_right.y)
    pyautogui.tripleClick()
    sleep(1)

    #вводим текст
    pyperclip.copy(f"Трансформатор тока T{number}")


    pyautogui.press('backspace')
    sleep(1)

    #вводим текст
    keyboard.press_and_release('ctrl+v')
    sleep(1)

    #тыкаем на кнопку Применить
    apply_button_coord , recognition_result = find_template_on_screen(r'templates_images\\apply_button.jpg') 

    if not recognition_result:
        print("Не распознана кнопка Применить")
        exit()

    pyautogui.moveTo(apply_button_coord.center.x, 
                     apply_button_coord.center.y)
    pyautogui.click()

    sleep(1)

    #тыкаем на кнопку ОК
    ok_button_coord , recognition_result = find_template_on_screen(r'templates_images\\OK_button.jpg') 

    if not recognition_result:
        print("Не распознана кнопка ОК")
        exit()

    pyautogui.moveTo(ok_button_coord.center.x, 
                     ok_button_coord.center.y)
    pyautogui.click()

    sleep(1)



 

#меняет привязки памяти панели
def change_Local_HMI_links(number):
   
    #активируем окно билдера чтобы окно замены стало неактивным и распознались его границы

    #активируем окно билдера
    EasyBuilder_window,recognition_result = find_window_by_name_part("EasyBuilder")

    if not recognition_result:
        print("Не найдено окно EasyBuilder")
        exit()


    focus_on_window(EasyBuilder_window)
    
    sleep(1)
    
    ################# РАСПОЗНАВАНИЕ ОКНА #################


    #скриншотим экран
    screenshot_image = np.array(pyautogui.screenshot())

    ######################
    #ОКНО
    ######################

    #находим на скрине крестик закрытия и по нему ищем верхнюю правую точку окна
    template_image = cv2.imread(r'templates_images\\FR_window_top_right_image.JPG')

    FR_window_top_right_coord, recognition_result = find_template_on_image(screenshot_image,template_image)

    if not recognition_result:
        print("Не удалось распознать изображение правой верхней границы окна")
        exit()

    new_area_point1 = Point(x = FR_window_top_right_coord.top_right.x,
                           y = FR_window_top_right_coord.top_right.y)
    

    #находим на скрине левую нижнюю часть окна и по ней ищем нижнюю левую точку окна
    template_image = cv2.imread(r'templates_images\\FR_window_bottom_left_image.JPG')

    FR_window_bottom_left_coord, recognition_result = find_template_on_image(screenshot_image,template_image)

    if not recognition_result:
        print("Не удалось распознать изображение левой нижней границы окна")
        exit()

    new_area_point2 = Point(x = FR_window_bottom_left_coord.bottom_left.x,
                               y = FR_window_bottom_left_coord.bottom_left.y)
    
    #по найденным точкам выдергиваем область с окном
    window_area = build_area_from_points(new_area_point1,new_area_point2)

    #вырезаем изображение окна
    window_area_image =  refresh_area_image(window_area)
    

    #находим на окне вкладки и по их координатам отделяем часть региона поиска
    template_image = cv2.imread(r'templates_images\\FR_window_tabs_image.JPG')

    FR_windows_tabs_coord, recognition_result = find_template_on_image(window_area_image,template_image)

    

    if not recognition_result:
        print("Не удалось распознать изображение вкладок окна")
        exit()

    FR_windows_tabs_coord = convert_to_screen_coordinates(window_area,FR_windows_tabs_coord)    

    new_area_point1 = Point(x = FR_windows_tabs_coord.top_left.x,
                             y = FR_windows_tabs_coord.top_left.y)
    

    new_area_point2 = Point(x = FR_window_top_right_coord.bottom_right.x,
                           y = FR_window_top_right_coord.bottom_right.y)
    
    #по найденным точкам выдергиваем изображение региона поиска
    search_region_area = build_area_from_points(new_area_point1,new_area_point2)

    search_region_image =  refresh_area_image(search_region_area)
    


    #находим на окне линию и  по  координатам отделяем часть настроек поиска
    template_image = cv2.imread(r'templates_images\\FR_window_search_replace_border_image.JPG')

    FR_search_replace_border_coord, recognition_result = find_template_on_image(window_area_image,template_image)

    if not recognition_result:
        print("Не удалось распознать изображение разделительной линии окна")
        exit()

    FR_search_replace_border_coord = convert_to_screen_coordinates(window_area,FR_search_replace_border_coord) 


    new_area_point1 = Point(x = FR_windows_tabs_coord.bottom_left.x,
                           y = FR_windows_tabs_coord.bottom_left.y)
    

    new_area_point2 = Point(x = FR_search_replace_border_coord.top_right.x,
                           y = FR_search_replace_border_coord.top_right.y)


    #по найденным точкам выдергиваем нужный кусок
    search_settings_area = build_area_from_points(new_area_point1,new_area_point2)
    

    search_settings_image =  refresh_area_image(search_settings_area)
    


    #находим на окне шаблон
    template_image = cv2.imread(r'templates_images\\FR_window_replace_settings_end.JPG')

    FR_replace_settings_end_coord, recognition_result = find_template_on_image(window_area_image,template_image)

    if not recognition_result:
        print("Не удалось распознать конец области настроек замены ")
        exit()

    FR_replace_settings_end_coord = convert_to_screen_coordinates(window_area,FR_replace_settings_end_coord) 


    new_area_point1 = Point(x = FR_replace_settings_end_coord.top_right.x,
                            y = FR_replace_settings_end_coord.top_right.y)
    

    new_area_point2 = Point(x = FR_search_replace_border_coord.bottom_left.x,
                            y = FR_search_replace_border_coord.bottom_left.y)



    #по найденным точкам выдергиваем нужный кусок
    replace_settings_area = build_area_from_points(new_area_point1,new_area_point2)


    replace_settings_image =  refresh_area_image(replace_settings_area)
    








    ################# ВЫСТАВЛЕНИЕ НАСТРОЕК #################


    ######## РЕГИОН ПОИСКА ##########

    #ищем метку "Найти" в регионе поиска

    find_label_image = cv2.imread(r'templates_images\\find_label.JPG')

    find_label_coord, recognition_result = find_template_on_image(search_region_image,find_label_image)

    if not recognition_result:
        print("Не удалось распознать метку найти ")
        exit()

    find_label_coord = convert_to_screen_coordinates(search_region_area,find_label_coord) 


    #ищем галочку выпадающего списка в регионе поиска

    dropdown_list_check_image = cv2.imread(r'templates_images\\dropdown_list_check.JPG')

    dropdown_list_check_coord, recognition_result = find_template_on_image(search_region_image,dropdown_list_check_image)

    if not recognition_result:
        print("Не удалось распознать галочку выпадающего списка ")
        exit()

    dropdown_list_check_coord = convert_to_screen_coordinates(search_region_area,dropdown_list_check_coord) 


    #ищем среднюю точку между меткой "Найти" и галочкой списка

    midpoint_of_dropdown_list = find_midpoint_between_areas(find_label_coord,dropdown_list_check_coord)

    #тыкаем в эту точку и вводим туда "Текущее окно"

    pyautogui.moveTo(midpoint_of_dropdown_list.x,midpoint_of_dropdown_list.y)
    pyautogui.click()
    sleep(0.5)
    pyperclip.copy("Текущее окно")
    keyboard.press_and_release('ctrl + v')
    sleep(1.5)
    keyboard.press_and_release('enter')




    #ищем метку "Адрес слова" в области Адрес слова/бита

    word_address_label_image = cv2.imread(r'templates_images\\word_address_label.JPG')

    word_address_label_coord, recognition_result = find_template_on_image(search_settings_image,word_address_label_image)

    if not recognition_result:
        print("Не удалось распознать метку адрес слова ")
        exit()

    word_address_label_coord = convert_to_screen_coordinates(search_settings_area,word_address_label_coord) 

    #тыкаем в эту метку
    pyautogui.moveTo(word_address_label_coord.center.x,
                     word_address_label_coord.center.y)
    pyautogui.click()
    sleep(2)



    #Настройка устройства поиска

    #выделяем область с устройством поиска


    #находим метку "Устройство" 
    device_label_image = cv2.imread(r'templates_images\\device_label.JPG')

    device_label_coord, recognition_result = find_template_on_image(search_settings_image,device_label_image)

    device_label_coord = convert_to_screen_coordinates(search_settings_area,device_label_coord)


    #выделяем подобласть устройства поиска

    new_area_point1 = Point(x = device_label_coord.bottom_left.x,
                            y = device_label_coord.bottom_left.y)
    
    new_area_point2 = Point(x = search_settings_area.top_right.x,
                            y = word_address_label_coord.bottom_right.y)    


    device_area = build_area_from_points(new_area_point1,new_area_point2)

    device_image =  refresh_area_image(device_area)
    

    #в этой подобласти ищем галку выпадающего списка

    dropdown_list_check_coord, recognition_result = find_template_on_image(device_image,dropdown_list_check_image)

    if not recognition_result:
        print("Не удалось распознать галочку выпадающего списка ")
        exit()

    dropdown_list_check_coord = convert_to_screen_coordinates(device_area,dropdown_list_check_coord) 

    

    #ищем среднюю точку между меткой "Устройство" и галочкой списка

    midpoint_of_dropdown_list = find_midpoint_between_areas(device_label_coord,dropdown_list_check_coord)

    #тыкаем в эту точку и выбираем первый пункт списка

    pyautogui.moveTo(midpoint_of_dropdown_list.x,midpoint_of_dropdown_list.y)
    pyautogui.click()
    sleep(1)
    keyboard.press_and_release('page up')
    sleep(0.5)
    keyboard.press_and_release('enter')
    pyautogui.moveTo(device_label_coord.center.x,
                     device_label_coord.center.y)
    
    sleep(1)


    #область изменилась, обновляем область настроек поиска
    search_settings_image = refresh_area_image(search_settings_area)

    #Тыкаем галку пользовательская метка


    #находим область с меткой "Пользовательская метка"

    user_mark_label_image = cv2.imread(r'templates_images\\user_mark_label.JPG')

    user_mark_label_coord, recognition_result = find_template_on_image(search_settings_image,user_mark_label_image)

    if not recognition_result:
        print("Не удалось распознать надпись пользовательская метка ")
        exit()
    
    user_mark_label_coord = convert_to_screen_coordinates(search_settings_area,user_mark_label_coord) 



    #создаем подобласть для поиска чекбокса 

    #слева от надписи "пользовательская метка" 
    #квадрат со стороной в 2 ширины надписи (относительно средней точки левой стороны)

    label_area_width = user_mark_label_coord.bottom_left.y - user_mark_label_coord.top_left.y


    new_area_point1 = Point(x = user_mark_label_coord.mid_left.x - 2 * label_area_width,
                            y = user_mark_label_coord.mid_left.y + label_area_width)
    
    new_area_point2 = Point(x = user_mark_label_coord.mid_left.x,
                            y = user_mark_label_coord.mid_left.y  - label_area_width)
    

    user_mark_checkbox_area = build_area_from_points(new_area_point1,new_area_point2)


    user_mark_checkbox_area_image = refresh_area_image(user_mark_checkbox_area)

    #ищем на созданной подобласти чекбокс (пустой или чекнутый)

    checkbox_checked_image = cv2.imread(r'templates_images\\checkbox_checked.JPG')
    checkbox_unchecked_image = cv2.imread(r'templates_images\\checkbox_unchecked.JPG')

    checked_coord, recognition_result_checked = find_template_on_image(user_mark_checkbox_area_image,checkbox_checked_image)
    unchecked_coord, recognition_result_unchecked = find_template_on_image(user_mark_checkbox_area_image,checkbox_unchecked_image)


    

    if recognition_result_checked and not recognition_result_unchecked: 
        #если галочка точно выставлена
        user_mark_checkbox_coord = convert_to_screen_coordinates(user_mark_checkbox_area,checked_coord)
        print("Пользовательская метка включена")

    elif not recognition_result_checked and recognition_result_unchecked: 
        #если галочка точно не выставлена

        user_mark_checkbox_coord = convert_to_screen_coordinates(user_mark_checkbox_area,unchecked_coord)
        print("Пользовательская метка отключена")

        #ставим галочку
        pyautogui.moveTo(user_mark_checkbox_coord.center.x,
                         user_mark_checkbox_coord.center.y)
        pyautogui.click()

    else:                                                                   
        #ошибка распознавания

        print ("Не удалось однозначно определить состояние чекбокса пользовательской метки")
        exit()

    sleep(3)
    
    #область изменилась, обновляем область настроек поиска

    search_settings_image = refresh_area_image(search_settings_area)

    #Вводим тэг поиска

    #находим область с меткой "Tag"

    tag_label_image = cv2.imread(r'templates_images\\tag_label.JPG')

    tag_label_coord, recognition_result = find_template_on_image(search_settings_image,tag_label_image)

    if not recognition_result:
        print("Не удалось распознать надпись tag ")
        exit()
    
    tag_label_coord = convert_to_screen_coordinates(search_settings_area,tag_label_coord)    

    #выделяем подобласть тэга поиска

    new_area_point1 = Point(x = tag_label_coord.top_left.x,
                            y = tag_label_coord.top_left.y)
    
    new_area_point2 = Point(x = device_area.bottom_right.x,
                            y = tag_label_coord.bottom_right.y)    


    tag_area = build_area_from_points(new_area_point1,new_area_point2)

    tag_search_area_image =  refresh_area_image(tag_area)
    

    #в этой подобласти ищем галку выпадающего списка

    dropdown_list_check_coord, recognition_result = find_template_on_image(tag_search_area_image,dropdown_list_check_image)

    if not recognition_result:
        print("Не удалось распознать галочку выпадающего списка ")
        exit()

    dropdown_list_check_coord = convert_to_screen_coordinates(tag_area,dropdown_list_check_coord) 

    #ищем среднюю точку между меткой "Tag" и галочкой списка

    midpoint_of_dropdown_list = find_midpoint_between_areas(tag_label_coord,dropdown_list_check_coord)

    #тыкаем в эту точку и вставляем текст поиска

    pyautogui.moveTo(midpoint_of_dropdown_list.x,midpoint_of_dropdown_list.y)
    pyautogui.click()
    sleep(1)
    pyperclip.copy("T1_")
    sleep(1)
    keyboard.press_and_release('ctrl + v')
    sleep(1) 


    
 ######## ОБЛАСТЬ НАСТРОЕК ЗАМЕНЫ ##########

    #Настройка устройства замены

    #выделяем область с устройством замены


    #находим метку "Устройство" 
    device_label_image = cv2.imread(r'templates_images\\device_label.JPG')

    device_label_coord, recognition_result = find_template_on_image(replace_settings_image,device_label_image)

    device_label_coord = convert_to_screen_coordinates(replace_settings_area,device_label_coord)


    #выделяем подобласть устройства поиска

    new_area_point1 = Point(x = device_label_coord.bottom_left.x,
                            y = device_label_coord.bottom_left.y)
    
    new_area_point2 = Point(x = replace_settings_area.top_right.x,
                            y = device_label_coord.top_right.y)    


    device_area = build_area_from_points(new_area_point1,new_area_point2)

    device_image =  refresh_area_image(device_area)
    
    

    #в этой подобласти ищем галку выпадающего списка

    dropdown_list_check_coord, recognition_result = find_template_on_image(device_image,dropdown_list_check_image)

    if not recognition_result:
        print("Не удалось распознать галочку выпадающего списка ")
        exit()

    dropdown_list_check_coord = convert_to_screen_coordinates(device_area,dropdown_list_check_coord) 

    

    #ищем среднюю точку между меткой "Устройство" и галочкой списка

    midpoint_of_dropdown_list = find_midpoint_between_areas(device_label_coord,dropdown_list_check_coord)

    #тыкаем в эту точку и выбираем первый пункт списка

    pyautogui.moveTo(midpoint_of_dropdown_list.x,midpoint_of_dropdown_list.y)
    pyautogui.click()
    sleep(1)
    keyboard.press_and_release('page up')
    sleep(0.5)
    keyboard.press_and_release('enter')
    pyautogui.moveTo(device_label_coord.center.x,
                     device_label_coord.center.y)
    
    sleep(1)

    #область изменилась, обновляем область настроек замены

    replace_settings_image = refresh_area_image(replace_settings_area)

    #Тыкаем галку пользовательская метка

    #находим область с меткой "Пользовательская метка"

    user_mark_label_image = cv2.imread(r'templates_images\\user_mark_label.JPG')

    user_mark_label_coord, recognition_result = find_template_on_image(replace_settings_image,user_mark_label_image)

    if not recognition_result:
        print("Не удалось распознать надпись пользовательская метка ")
        exit()
    
    user_mark_label_coord = convert_to_screen_coordinates(replace_settings_area,user_mark_label_coord) 



    #создаем подобласть для поиска чекбокса 

    #слева от надписи "пользовательская метка" 
    #квадрат со стороной в 2 ширины надписи (относительно средней точки левой стороны)

    label_area_width = user_mark_label_coord.bottom_left.y - user_mark_label_coord.top_left.y


    new_area_point1 = Point(x = user_mark_label_coord.mid_left.x - 2 * label_area_width,
                            y = user_mark_label_coord.mid_left.y + label_area_width)
    
    new_area_point2 = Point(x = user_mark_label_coord.mid_left.x,
                            y = user_mark_label_coord.mid_left.y  - label_area_width)
    

    user_mark_checkbox_area = build_area_from_points(new_area_point1,new_area_point2)



    user_mark_checkbox_area_image = refresh_area_image(user_mark_checkbox_area)

    #ищем на созданной подобласти чекбокс (пустой или чекнутый)

    checkbox_checked_image = cv2.imread(r'templates_images\\checkbox_checked.JPG')
    checkbox_unchecked_image = cv2.imread(r'templates_images\\checkbox_unchecked.JPG')

    checked_coord, recognition_result_checked = find_template_on_image(user_mark_checkbox_area_image,checkbox_checked_image)
    unchecked_coord, recognition_result_unchecked = find_template_on_image(user_mark_checkbox_area_image,checkbox_unchecked_image)


    

    if recognition_result_checked and not recognition_result_unchecked: 
        #если галочка точно выставлена
        user_mark_checkbox_coord = convert_to_screen_coordinates(user_mark_checkbox_area,checked_coord)
        print("Пользовательская метка включена")

    elif not recognition_result_checked and recognition_result_unchecked: 
        #если галочка точно не выставлена

        user_mark_checkbox_coord = convert_to_screen_coordinates(user_mark_checkbox_area,unchecked_coord)
        print("Пользовательская метка отключена")

        #ставим галочку
        pyautogui.moveTo(user_mark_checkbox_coord.center.x,
                         user_mark_checkbox_coord.center.y)
        pyautogui.click()


    else:                                                                   
        #ошибка распознавания

        print ("Не удалось однозначно определить состояние чекбокса пользовательской метки")
        exit()

    sleep(3)

    #область изменилась, обновляем область настроек замены


    replace_settings_image = refresh_area_image(replace_settings_area)


    #Вводим тэг поиска

    #находим область с меткой "Tag"

    tag_label_image = cv2.imread(r'templates_images\\tag_label.JPG')

    tag_label_coord, recognition_result = find_template_on_image(replace_settings_image,tag_label_image)

    if not recognition_result:
        print("Не удалось распознать надпись tag ")
        exit()
    
    tag_label_coord = convert_to_screen_coordinates(replace_settings_area,tag_label_coord)    

    #выделяем подобласть тэга поиска

    new_area_point1 = Point(x = tag_label_coord.top_left.x,
                            y = tag_label_coord.top_left.y)
    
    new_area_point2 = Point(x = device_area.bottom_right.x,
                            y = tag_label_coord.bottom_right.y)    


    tag_area = build_area_from_points(new_area_point1,new_area_point2)


    tag_search_area_image =  refresh_area_image(tag_area)
    

    #в этой подобласти ищем галку выпадающего списка

    dropdown_list_check_coord, recognition_result = find_template_on_image(tag_search_area_image,dropdown_list_check_image)

    if not recognition_result:
        print("Не удалось распознать галочку выпадающего списка ")
        exit()

    dropdown_list_check_coord = convert_to_screen_coordinates(tag_area,dropdown_list_check_coord) 

    #ищем среднюю точку между меткой "Tag" и галочкой списка

    midpoint_of_dropdown_list = find_midpoint_between_areas(tag_label_coord,dropdown_list_check_coord)

    #тыкаем в эту точку и вставляем текст поиска

    pyautogui.moveTo(midpoint_of_dropdown_list.x,midpoint_of_dropdown_list.y)
    pyautogui.click()
    sleep(1)
    pyperclip.copy(f"T{number}_")
    sleep(1)
    keyboard.press_and_release('ctrl + v')
    sleep(1) 

    
    #находим на окне кнопку найти
    template_image = cv2.imread(r'templates_images\\find_button.JPG')

    find_button_coord, recognition_result = find_template_on_image(window_area_image,template_image)

    

    if not recognition_result:
        print("Не удалось распознать кнопку найти")
        exit()

    find_button_coord = convert_to_screen_coordinates(window_area,find_button_coord)    
   
    #тыкаем в кнопку найти
    pyautogui.moveTo(find_button_coord.center.x,
                     find_button_coord.center.y)
    pyautogui.click()

    sleep(3)





    #находим на окне кнопку заменить все
    template_image = cv2.imread(r'templates_images\\replace_all_button.JPG')

    replace_all_button_coord, recognition_result = find_template_on_image(window_area_image,template_image)

    

    if not recognition_result:
        print("Не удалось распознать кнопку заменить все")
        exit()

    replace_all_button_coord = convert_to_screen_coordinates(window_area,replace_all_button_coord)    
   
    #тыкаем в кнопку заменить все
    pyautogui.moveTo(replace_all_button_coord.center.x,
                     replace_all_button_coord.center.y)
    pyautogui.click()

    sleep(3)





#меняет привязки модбаса(word)
def change_MB_links_words(number):

       
    #активируем окно билдера чтобы окно замены стало неактивным и распознались его границы

    #активируем окно билдера
    EasyBuilder_window,recognition_result = find_window_by_name_part("EasyBuilder")

    if not recognition_result:
        print("Не найдено окно EasyBuilder")
        exit()


    focus_on_window(EasyBuilder_window)
    sleep(1)
    
    ################# РАСПОЗНАВАНИЕ ОКНА #################


    #скриншотим экран
    screenshot_image = np.array(pyautogui.screenshot())

    ######################
    #ОКНО
    ######################

    #находим на скрине крестик закрытия и по нему ищем верхнюю правую точку окна
    template_image = cv2.imread(r'templates_images\\FR_window_top_right_image.JPG')

    FR_window_top_right_coord, recognition_result = find_template_on_image(screenshot_image,template_image)

    if not recognition_result:
        print("Не удалось распознать изображение правой верхней границы окна")
        exit()

    new_area_point1 = Point(x = FR_window_top_right_coord.top_right.x,
                           y = FR_window_top_right_coord.top_right.y)
    

    #находим на скрине левую нижнюю часть окна и по ней ищем нижнюю левую точку окна
    template_image = cv2.imread(r'templates_images\\FR_window_bottom_left_image.JPG')

    FR_window_bottom_left_coord, recognition_result = find_template_on_image(screenshot_image,template_image)

    if not recognition_result:
        print("Не удалось распознать изображение левой нижней границы окна")
        exit()

    new_area_point2 = Point(x = FR_window_bottom_left_coord.bottom_left.x,
                               y = FR_window_bottom_left_coord.bottom_left.y)
    
    #по найденным точкам выдергиваем область с окном
    window_area = build_area_from_points(new_area_point1,new_area_point2)

    #вырезаем изображение окна
    window_area_image =  refresh_area_image(window_area)
    

    #находим на окне вкладки и по их координатам отделяем часть региона поиска
    template_image = cv2.imread(r'templates_images\\FR_window_tabs_image.JPG')

    FR_windows_tabs_coord, recognition_result = find_template_on_image(window_area_image,template_image)

    

    if not recognition_result:
        print("Не удалось распознать изображение вкладок окна")
        exit()

    FR_windows_tabs_coord = convert_to_screen_coordinates(window_area,FR_windows_tabs_coord)    

    new_area_point1 = Point(x = FR_windows_tabs_coord.top_left.x,
                             y = FR_windows_tabs_coord.top_left.y)
    

    new_area_point2 = Point(x = FR_window_top_right_coord.bottom_right.x,
                           y = FR_window_top_right_coord.bottom_right.y)
    
    #по найденным точкам выдергиваем изображение региона поиска
    search_region_area = build_area_from_points(new_area_point1,new_area_point2)

    search_region_image =  refresh_area_image(search_region_area)
    


    #находим на окне линию и  по  координатам отделяем часть региона поиска
    template_image = cv2.imread(r'templates_images\\FR_window_search_replace_border_image.JPG')

    FR_search_replace_border_coord, recognition_result = find_template_on_image(window_area_image,template_image)

    if not recognition_result:
        print("Не удалось распознать изображение разделительной линии окна")
        exit()

    FR_search_replace_border_coord = convert_to_screen_coordinates(window_area,FR_search_replace_border_coord) 


    new_area_point1 = Point(x = FR_windows_tabs_coord.bottom_left.x,
                           y = FR_windows_tabs_coord.bottom_left.y)
    

    new_area_point2 = Point(x = FR_search_replace_border_coord.top_right.x,
                           y = FR_search_replace_border_coord.top_right.y)


    #по найденным точкам выдергиваем нужный кусок
    search_settings_area = build_area_from_points(new_area_point1,new_area_point2)
    

    search_settings_image =  refresh_area_image(search_settings_area)
    


    #находим на окне шаблон
    template_image = cv2.imread(r'templates_images\\FR_window_replace_settings_end.JPG')

    FR_replace_settings_end_coord, recognition_result = find_template_on_image(window_area_image,template_image)

    if not recognition_result:
        print("Не удалось распознать конец области настроек замены ")
        exit()

    FR_replace_settings_end_coord = convert_to_screen_coordinates(window_area,FR_replace_settings_end_coord) 


    new_area_point1 = Point(x = FR_replace_settings_end_coord.top_right.x,
                            y = FR_replace_settings_end_coord.top_right.y)
    

    new_area_point2 = Point(x = FR_search_replace_border_coord.bottom_left.x,
                            y = FR_search_replace_border_coord.bottom_left.y)



    #по найденным точкам выдергиваем нужный кусок
    replace_settings_area = build_area_from_points(new_area_point1,new_area_point2)

    #contour_template_on_screenshot(replace_settings_area)

    replace_settings_image =  refresh_area_image(replace_settings_area)
    








    ################# ВЫСТАВЛЕНИЕ НАСТРОЕК #################


    ######## РЕГИОН ПОИСКА ##########

    #ищем метку "Найти" в регионе поиска

    # find_label_image = cv2.imread(r'templates_images\\find_label.JPG')

    # find_label_coord, recognition_result = find_template_on_image(search_region_image,find_label_image)

    
    # if not recognition_result:
    #     print("Не удалось распознать метку найти ")
    #     exit() 

    # find_label_coord = convert_to_screen_coordinates(search_region_area,find_label_coord) 


    # #ищем галочку выпадающего списка в регионе поиска

    # dropdown_list_check_image = cv2.imread(r'templates_images\\dropdown_list_check.JPG')

    # dropdown_list_check_coord, recognition_result = find_template_on_image(search_region_image,dropdown_list_check_image)

    # if not recognition_result:
    #     print("Не удалось распознать галочку выпадающего списка ")
    #     exit()

    # dropdown_list_check_coord = convert_to_screen_coordinates(search_region_area,dropdown_list_check_coord) 


    # #ищем среднюю точку между меткой "Найти" и галочкой списка

    # midpoint_of_dropdown_list = find_midpoint_between_areas(find_label_coord,dropdown_list_check_coord)

    # #тыкаем в эту точку и вводим туда "Текущее окно"

    # pyautogui.moveTo(midpoint_of_dropdown_list.x,midpoint_of_dropdown_list.y)
    # pyautogui.click()
    # sleep(0.5)
    # pyperclip.copy("Текущее окно")
    # keyboard.press_and_release('ctrl + v')
    # sleep(1)
    # keyboard.press_and_release('enter')




    #ищем метку "Адрес слова" в области Адрес слова/бита

    word_address_label_image = cv2.imread(r'templates_images\\word_address_label.JPG')

    word_address_label_coord, recognition_result = find_template_on_image(search_settings_image,word_address_label_image)

    if not recognition_result:
        print("Не удалось распознать метку адрес слова ")
        exit()

    word_address_label_coord = convert_to_screen_coordinates(search_settings_area,word_address_label_coord) 

    #тыкаем в эту метку
    # pyautogui.moveTo(word_address_label_coord.center.x,
    #                  word_address_label_coord.center.y)
    # pyautogui.click()
    # sleep(2)



    #Настройка устройства поиска

    #выделяем область с устройством поиска


    #находим метку "Устройство" 
    device_label_image = cv2.imread(r'templates_images\\device_label.JPG')

    device_label_coord, recognition_result = find_template_on_image(search_settings_image,device_label_image)

    device_label_coord = convert_to_screen_coordinates(search_settings_area,device_label_coord)


    #выделяем подобласть устройства поиска

    new_area_point1 = Point(x = device_label_coord.bottom_left.x,
                            y = device_label_coord.bottom_left.y)
    
    new_area_point2 = Point(x = search_settings_area.top_right.x,
                            y = word_address_label_coord.bottom_right.y)    


    device_area = build_area_from_points(new_area_point1,new_area_point2)

    device_image =  refresh_area_image(device_area)
    



    #в этой подобласти ищем галку выпадающего списка

    dropdown_list_check_image = cv2.imread(r'templates_images\\dropdown_list_check.JPG')

    dropdown_list_check_coord, recognition_result = find_template_on_image(device_image,dropdown_list_check_image)

    if not recognition_result:
        print("Не удалось распознать галочку выпадающего списка ")
        exit()

    dropdown_list_check_coord = convert_to_screen_coordinates(device_area,dropdown_list_check_coord) 

    

    #ищем среднюю точку между меткой "Устройство" и галочкой списка

    midpoint_of_dropdown_list = find_midpoint_between_areas(device_label_coord,dropdown_list_check_coord)

    #тыкаем в эту точку и выбираем 3й пункт списка

    pyautogui.moveTo(midpoint_of_dropdown_list.x,midpoint_of_dropdown_list.y)
    pyautogui.click()
    sleep(1)
    keyboard.press_and_release('page up')
    sleep(0.5)

    for n in range(2):
        keyboard.press_and_release('down')
        sleep(0.5)

    keyboard.press_and_release('enter')
    pyautogui.moveTo(device_label_coord.center.x,
                     device_label_coord.center.y)
    sleep(1)

    #область изменилась, обновляем область настроек поиска
  

    search_settings_image = refresh_area_image(search_settings_area)

    #Тыкаем галку пользовательская метка


    #находим область с меткой "Пользовательская метка"

    user_mark_label_image = cv2.imread(r'templates_images\\user_mark_label.JPG')

    user_mark_label_coord, recognition_result = find_template_on_image(search_settings_image,user_mark_label_image)

    if not recognition_result:
        print("Не удалось распознать надпись пользовательская метка ")
        exit()
    
    user_mark_label_coord = convert_to_screen_coordinates(search_settings_area,user_mark_label_coord) 



    #создаем подобласть для поиска чекбокса 

    #слева от надписи "пользовательская метка" 
    #квадрат со стороной в 2 ширины надписи (относительно средней точки левой стороны)

    label_area_width = user_mark_label_coord.bottom_left.y - user_mark_label_coord.top_left.y


    new_area_point1 = Point(x = user_mark_label_coord.mid_left.x - 2 * label_area_width,
                            y = user_mark_label_coord.mid_left.y + label_area_width)
    
    new_area_point2 = Point(x = user_mark_label_coord.mid_left.x,
                            y = user_mark_label_coord.mid_left.y  - label_area_width)
    

    user_mark_checkbox_area = build_area_from_points(new_area_point1,new_area_point2)


    user_mark_checkbox_area_image = refresh_area_image(user_mark_checkbox_area)

    #ищем на созданной подобласти чекбокс (пустой или чекнутый)

    checkbox_checked_image = cv2.imread(r'templates_images\\checkbox_checked.JPG')
    checkbox_unchecked_image = cv2.imread(r'templates_images\\checkbox_unchecked.JPG')

    checked_coord, recognition_result_checked = find_template_on_image(user_mark_checkbox_area_image,checkbox_checked_image)
    unchecked_coord, recognition_result_unchecked = find_template_on_image(user_mark_checkbox_area_image,checkbox_unchecked_image)


    

    if recognition_result_checked and not recognition_result_unchecked: 
        #если галочка точно выставлена
        user_mark_checkbox_coord = convert_to_screen_coordinates(user_mark_checkbox_area,checked_coord)
        print("Пользовательская метка включена")

    elif not recognition_result_checked and recognition_result_unchecked: 
        #если галочка точно не выставлена

        user_mark_checkbox_coord = convert_to_screen_coordinates(user_mark_checkbox_area,unchecked_coord)
        print("Пользовательская метка отключена")

        #ставим галочку
        pyautogui.moveTo(user_mark_checkbox_coord.center.x,
                         user_mark_checkbox_coord.center.y)
        pyautogui.click()

    else:                                                                   
        #ошибка распознавания

        print ("Не удалось однозначно определить состояние чекбокса пользовательской метки")
        exit()

    sleep(3)
    

    #область изменилась, обновляем область настроек поиска


    search_settings_image = refresh_area_image(search_settings_area)

    #Вводим тэг поиска

    #находим область с меткой "Tag"

    tag_label_image = cv2.imread(r'templates_images\\tag_label.JPG')

    tag_label_coord, recognition_result = find_template_on_image(search_settings_image,tag_label_image)

    if not recognition_result:
        print("Не удалось распознать надпись tag ")
        exit()
    
    tag_label_coord = convert_to_screen_coordinates(search_settings_area,tag_label_coord)    

    #выделяем подобласть тэга поиска

    new_area_point1 = Point(x = tag_label_coord.top_left.x,
                            y = tag_label_coord.top_left.y)
    
    new_area_point2 = Point(x = device_area.bottom_right.x,
                            y = tag_label_coord.bottom_right.y)    


    tag_area = build_area_from_points(new_area_point1,new_area_point2)

    tag_search_area_image =  refresh_area_image(tag_area)
    

    #в этой подобласти ищем галку выпадающего списка

    dropdown_list_check_coord, recognition_result = find_template_on_image(tag_search_area_image,dropdown_list_check_image)

    if not recognition_result:
        print("Не удалось распознать галочку выпадающего списка ")
        exit()

    dropdown_list_check_coord = convert_to_screen_coordinates(tag_area,dropdown_list_check_coord) 

    #ищем среднюю точку между меткой "Tag" и галочкой списка

    midpoint_of_dropdown_list = find_midpoint_between_areas(tag_label_coord,dropdown_list_check_coord)

    #тыкаем в эту точку и вставляем текст поиска

    pyautogui.moveTo(midpoint_of_dropdown_list.x,midpoint_of_dropdown_list.y)
    pyautogui.click()
    sleep(1)
    pyperclip.copy("T1_")
    sleep(1)
    keyboard.press_and_release('ctrl + v')
    sleep(1) 


    
 ######## ОБЛАСТЬ НАСТРОЕК ЗАМЕНЫ ##########

    #Настройка устройства замены

    #выделяем область с устройством замены


    #находим метку "Устройство" 
    device_label_image = cv2.imread(r'templates_images\\device_label.JPG')

    device_label_coord, recognition_result = find_template_on_image(replace_settings_image,device_label_image)

    device_label_coord = convert_to_screen_coordinates(replace_settings_area,device_label_coord)


    #выделяем подобласть устройства поиска

    new_area_point1 = Point(x = device_label_coord.bottom_left.x,
                            y = device_label_coord.bottom_left.y)
    
    new_area_point2 = Point(x = replace_settings_area.top_right.x,
                            y = device_label_coord.top_right.y)    


    device_area = build_area_from_points(new_area_point1,new_area_point2)

    device_image =  refresh_area_image(device_area)
    
    

    #в этой подобласти ищем галку выпадающего списка

    dropdown_list_check_coord, recognition_result = find_template_on_image(device_image,dropdown_list_check_image)

    if not recognition_result:
        print("Не удалось распознать галочку выпадающего списка ")
        exit()

    dropdown_list_check_coord = convert_to_screen_coordinates(device_area,dropdown_list_check_coord) 

    

    #ищем среднюю точку между меткой "Устройство" и галочкой списка

    midpoint_of_dropdown_list = find_midpoint_between_areas(device_label_coord,dropdown_list_check_coord)

    #тыкаем в эту точку и выбираем 3й пункт списка

    pyautogui.moveTo(midpoint_of_dropdown_list.x,midpoint_of_dropdown_list.y)
    pyautogui.click()
    sleep(1)
    keyboard.press_and_release('page up')
    sleep(0.5)

    for n in range(2):
        keyboard.press_and_release('down')
        sleep(0.5)

    keyboard.press_and_release('enter')
    pyautogui.moveTo(device_label_coord.center.x,
                     device_label_coord.center.y)
    
    sleep(1)


    #область изменилась, обновляем область настроек замены


    replace_settings_image = refresh_area_image(replace_settings_area)

    #Тыкаем галку пользовательская метка

    #находим область с меткой "Пользовательская метка"

    user_mark_label_image = cv2.imread(r'templates_images\\user_mark_label.JPG')

    user_mark_label_coord, recognition_result = find_template_on_image(replace_settings_image,user_mark_label_image)

    if not recognition_result:
        print("Не удалось распознать надпись пользовательская метка ")
        exit()
    
    user_mark_label_coord = convert_to_screen_coordinates(replace_settings_area,user_mark_label_coord) 



    #создаем подобласть для поиска чекбокса 

    #слева от надписи "пользовательская метка" 
    #квадрат со стороной в 2 ширины надписи (относительно средней точки левой стороны)

    label_area_width = user_mark_label_coord.bottom_left.y - user_mark_label_coord.top_left.y


    new_area_point1 = Point(x = user_mark_label_coord.mid_left.x - 2 * label_area_width,
                            y = user_mark_label_coord.mid_left.y + label_area_width)
    
    new_area_point2 = Point(x = user_mark_label_coord.mid_left.x,
                            y = user_mark_label_coord.mid_left.y  - label_area_width)
    

    user_mark_checkbox_area = build_area_from_points(new_area_point1,new_area_point2)



    user_mark_checkbox_area_image = refresh_area_image(user_mark_checkbox_area)

    #ищем на созданной подобласти чекбокс (пустой или чекнутый)

    checkbox_checked_image = cv2.imread(r'templates_images\\checkbox_checked.JPG')
    checkbox_unchecked_image = cv2.imread(r'templates_images\\checkbox_unchecked.JPG')

    checked_coord, recognition_result_checked = find_template_on_image(user_mark_checkbox_area_image,checkbox_checked_image)
    unchecked_coord, recognition_result_unchecked = find_template_on_image(user_mark_checkbox_area_image,checkbox_unchecked_image)


    

    if recognition_result_checked and not recognition_result_unchecked: 
        #если галочка точно выставлена
        user_mark_checkbox_coord = convert_to_screen_coordinates(user_mark_checkbox_area,checked_coord)
        print("Пользовательская метка включена")

    elif not recognition_result_checked and recognition_result_unchecked: 
        #если галочка точно не выставлена

        user_mark_checkbox_coord = convert_to_screen_coordinates(user_mark_checkbox_area,unchecked_coord)
        print("Пользовательская метка отключена")

        #ставим галочку
        pyautogui.moveTo(user_mark_checkbox_coord.center.x,
                         user_mark_checkbox_coord.center.y)
        pyautogui.click()


    else:                                                                   
        #ошибка распознавания

        print ("Не удалось однозначно определить состояние чекбокса пользовательской метки")
        exit()

    sleep(3)

    #область изменилась, обновляем область настроек замены


    replace_settings_image = refresh_area_image(replace_settings_area)


    #Вводим тэг поиска

    #находим область с меткой "Tag"

    tag_label_image = cv2.imread(r'templates_images\\tag_label.JPG')

    tag_label_coord, recognition_result = find_template_on_image(replace_settings_image,tag_label_image)

    if not recognition_result:
        print("Не удалось распознать надпись tag ")
        exit()
    
    tag_label_coord = convert_to_screen_coordinates(replace_settings_area,tag_label_coord)    

    #выделяем подобласть тэга поиска

    new_area_point1 = Point(x = tag_label_coord.top_left.x,
                            y = tag_label_coord.top_left.y)
    
    new_area_point2 = Point(x = device_area.bottom_right.x,
                            y = tag_label_coord.bottom_right.y)    


    tag_area = build_area_from_points(new_area_point1,new_area_point2)


    tag_search_area_image =  refresh_area_image(tag_area)
    

    #в этой подобласти ищем галку выпадающего списка

    dropdown_list_check_coord, recognition_result = find_template_on_image(tag_search_area_image,dropdown_list_check_image)

    if not recognition_result:
        print("Не удалось распознать галочку выпадающего списка ")
        exit()

    dropdown_list_check_coord = convert_to_screen_coordinates(tag_area,dropdown_list_check_coord) 

    #ищем среднюю точку между меткой "Tag" и галочкой списка

    midpoint_of_dropdown_list = find_midpoint_between_areas(tag_label_coord,dropdown_list_check_coord)

    #тыкаем в эту точку и вставляем текст поиска

    pyautogui.moveTo(midpoint_of_dropdown_list.x,midpoint_of_dropdown_list.y)
    pyautogui.click()
    sleep(1)
    pyperclip.copy(f"T{number}_")
    sleep(1)
    keyboard.press_and_release('ctrl + v')
    sleep(1) 

    
    #находим на окне кнопку найти
    template_image = cv2.imread(r'templates_images\\find_button.JPG')

    find_button_coord, recognition_result = find_template_on_image(window_area_image,template_image)

    

    if not recognition_result:
        print("Не удалось распознать кнопку найти")
        exit()

    find_button_coord = convert_to_screen_coordinates(window_area,find_button_coord)    
   
    #тыкаем в кнопку найти
    pyautogui.moveTo(find_button_coord.center.x,
                     find_button_coord.center.y)
    pyautogui.click()

    sleep(3)





    #находим на окне кнопку заменить все
    template_image = cv2.imread(r'templates_images\\replace_all_button.JPG')

    replace_all_button_coord, recognition_result = find_template_on_image(window_area_image,template_image)

    

    if not recognition_result:
        print("Не удалось распознать кнопку заменить все")
        exit()

    replace_all_button_coord = convert_to_screen_coordinates(window_area,replace_all_button_coord)    
   
    #тыкаем в кнопку заменить все
    pyautogui.moveTo(replace_all_button_coord.center.x,
                     replace_all_button_coord.center.y)
    pyautogui.click()

    sleep(3)


    #выскакивает окошко с предупреждением - закрываем его
    #не выскакивает - просто продолжаем
    window_area_image = refresh_area_image(window_area)

    template_image = cv2.imread(r'templates_images\\warning_icon.JPG')

    _, recognition_result = find_template_on_image(window_area_image,template_image)


    if recognition_result: 
        print("Найдено окно предупреждения")

        keyboard.press_and_release('esc')
        sleep(2)

        window_area_image = refresh_area_image(window_area)
    else:
        print("Не найдено окно предупреждения")
        




    


    
  

#меняет привязки модбаса(bit)
def change_MB_links_bits(number):

       
    #активируем окно билдера чтобы окно замены стало неактивным и распознались его границы

    #активируем окно билдера
    EasyBuilder_window,recognition_result = find_window_by_name_part("EasyBuilder")

    if not recognition_result:
        print("Не найдено окно EasyBuilder")
        exit()


    focus_on_window(EasyBuilder_window)
    sleep(1)
    
    ################# РАСПОЗНАВАНИЕ ОКНА #################


    #скриншотим экран
    screenshot_image = np.array(pyautogui.screenshot())

    ######################
    #ОКНО
    ######################

    #находим на скрине крестик закрытия и по нему ищем верхнюю правую точку окна
    template_image = cv2.imread(r'templates_images\\FR_window_top_right_image.JPG')

    FR_window_top_right_coord, recognition_result = find_template_on_image(screenshot_image,template_image)

    if not recognition_result:
        print("Не удалось распознать изображение правой верхней границы окна")
        exit()

    new_area_point1 = Point(x = FR_window_top_right_coord.top_right.x,
                           y = FR_window_top_right_coord.top_right.y)
    

    #находим на скрине левую нижнюю часть окна и по ней ищем нижнюю левую точку окна
    template_image = cv2.imread(r'templates_images\\FR_window_bottom_left_image.JPG')

    FR_window_bottom_left_coord, recognition_result = find_template_on_image(screenshot_image,template_image)

    if not recognition_result:
        print("Не удалось распознать изображение левой нижней границы окна")
        exit()

    new_area_point2 = Point(x = FR_window_bottom_left_coord.bottom_left.x,
                               y = FR_window_bottom_left_coord.bottom_left.y)
    
    #по найденным точкам выдергиваем область с окном
    window_area = build_area_from_points(new_area_point1,new_area_point2)

    #вырезаем изображение окна
    window_area_image =  refresh_area_image(window_area)
    

    #находим на окне вкладки и по их координатам отделяем часть региона поиска
    template_image = cv2.imread(r'templates_images\\FR_window_tabs_image.JPG')

    FR_windows_tabs_coord, recognition_result = find_template_on_image(window_area_image,template_image)

    

    if not recognition_result:
        print("Не удалось распознать изображение вкладок окна")
        exit()

    FR_windows_tabs_coord = convert_to_screen_coordinates(window_area,FR_windows_tabs_coord)    

    new_area_point1 = Point(x = FR_windows_tabs_coord.top_left.x,
                             y = FR_windows_tabs_coord.top_left.y)
    

    new_area_point2 = Point(x = FR_window_top_right_coord.bottom_right.x,
                           y = FR_window_top_right_coord.bottom_right.y)
    
    #по найденным точкам выдергиваем изображение региона поиска
    search_region_area = build_area_from_points(new_area_point1,new_area_point2)

    search_region_image =  refresh_area_image(search_region_area)
    


    #находим на окне линию и  по  координатам отделяем часть региона поиска
    template_image = cv2.imread(r'templates_images\\FR_window_search_replace_border_image.JPG')

    FR_search_replace_border_coord, recognition_result = find_template_on_image(window_area_image,template_image)

    if not recognition_result:
        print("Не удалось распознать изображение разделительной линии окна")
        exit()

    FR_search_replace_border_coord = convert_to_screen_coordinates(window_area,FR_search_replace_border_coord) 


    new_area_point1 = Point(x = FR_windows_tabs_coord.bottom_left.x,
                           y = FR_windows_tabs_coord.bottom_left.y)
    

    new_area_point2 = Point(x = FR_search_replace_border_coord.top_right.x,
                           y = FR_search_replace_border_coord.top_right.y)


    #по найденным точкам выдергиваем нужный кусок
    search_settings_area = build_area_from_points(new_area_point1,new_area_point2)
    

    search_settings_image =  refresh_area_image(search_settings_area)
    


    #находим на окне шаблон
    template_image = cv2.imread(r'templates_images\\FR_window_replace_settings_end.JPG')

    FR_replace_settings_end_coord, recognition_result = find_template_on_image(window_area_image,template_image)

    if not recognition_result:
        print("Не удалось распознать конец области настроек замены ")
        exit()

    FR_replace_settings_end_coord = convert_to_screen_coordinates(window_area,FR_replace_settings_end_coord) 


    new_area_point1 = Point(x = FR_replace_settings_end_coord.top_right.x,
                            y = FR_replace_settings_end_coord.top_right.y)
    

    new_area_point2 = Point(x = FR_search_replace_border_coord.bottom_left.x,
                            y = FR_search_replace_border_coord.bottom_left.y)



    #по найденным точкам выдергиваем нужный кусок
    replace_settings_area = build_area_from_points(new_area_point1,new_area_point2)

    #contour_template_on_screenshot(replace_settings_area)

    replace_settings_image =  refresh_area_image(replace_settings_area)
    








  


    #ищем метку "Адрес бита" в области Адрес слова/бита

    bit_address_label_image = cv2.imread(r'templates_images\\bit_address_label.JPG')

    bit_address_label_coord, recognition_result = find_template_on_image(search_settings_image,bit_address_label_image)

    if not recognition_result:
        print("Не удалось распознать метку адрес бита ")
        exit()

    bit_address_label_coord = convert_to_screen_coordinates(search_settings_area,bit_address_label_coord) 

    #тыкаем в эту метку
    pyautogui.moveTo(bit_address_label_coord.center.x,
                     bit_address_label_coord.center.y)
    pyautogui.click()
    sleep(2)



    #Настройка устройства поиска

    #выделяем область с устройством поиска


    #находим метку "Устройство" 
    device_label_image = cv2.imread(r'templates_images\\device_label.JPG')

    device_label_coord, recognition_result = find_template_on_image(search_settings_image,device_label_image)

    device_label_coord = convert_to_screen_coordinates(search_settings_area,device_label_coord)


    #выделяем подобласть устройства поиска

    new_area_point1 = Point(x = device_label_coord.bottom_left.x,
                            y = device_label_coord.bottom_left.y)
    
    new_area_point2 = Point(x = search_settings_area.top_right.x,
                            y = bit_address_label_coord.bottom_right.y)    


    device_area = build_area_from_points(new_area_point1,new_area_point2)


    device_image =  refresh_area_image(device_area)
    



    #в этой подобласти ищем галку выпадающего списка

    dropdown_list_check_image = cv2.imread(r'templates_images\\dropdown_list_check.JPG')

    dropdown_list_check_coord, recognition_result = find_template_on_image(device_image,dropdown_list_check_image)

    if not recognition_result:
        print("Не удалось распознать галочку выпадающего списка ")
        exit()

    dropdown_list_check_coord = convert_to_screen_coordinates(device_area,dropdown_list_check_coord) 

    

    #ищем среднюю точку между меткой "Устройство" и галочкой списка

    midpoint_of_dropdown_list = find_midpoint_between_areas(device_label_coord,dropdown_list_check_coord)

    #тыкаем в эту точку и выбираем 3й пункт списка

    pyautogui.moveTo(midpoint_of_dropdown_list.x,midpoint_of_dropdown_list.y)
    pyautogui.click()
    sleep(1)
    keyboard.press_and_release('page up')
    sleep(0.5)

    for n in range(2):
        keyboard.press_and_release('down')
        sleep(0.5)

    keyboard.press_and_release('enter')
    pyautogui.moveTo(device_label_coord.center.x,
                     device_label_coord.center.y)
    sleep(1)


    #область изменилась, обновляем область настроек поиска


    search_settings_image = refresh_area_image(search_settings_area)

    #Тыкаем галку пользовательская метка


    #находим область с меткой "Пользовательская метка"

    user_mark_label_image = cv2.imread(r'templates_images\\user_mark_label.JPG')

    user_mark_label_coord, recognition_result = find_template_on_image(search_settings_image,user_mark_label_image)

    if not recognition_result:
        print("Не удалось распознать надпись пользовательская метка ")
        exit()
    
    user_mark_label_coord = convert_to_screen_coordinates(search_settings_area,user_mark_label_coord) 



    #создаем подобласть для поиска чекбокса 

    #слева от надписи "пользовательская метка" 
    #квадрат со стороной в 2 ширины надписи (относительно средней точки левой стороны)

    label_area_width = user_mark_label_coord.bottom_left.y - user_mark_label_coord.top_left.y


    new_area_point1 = Point(x = user_mark_label_coord.mid_left.x - 2 * label_area_width,
                            y = user_mark_label_coord.mid_left.y + label_area_width)
    
    new_area_point2 = Point(x = user_mark_label_coord.mid_left.x,
                            y = user_mark_label_coord.mid_left.y  - label_area_width)
    

    user_mark_checkbox_area = build_area_from_points(new_area_point1,new_area_point2)


    user_mark_checkbox_area_image = refresh_area_image(user_mark_checkbox_area)

    #ищем на созданной подобласти чекбокс (пустой или чекнутый)

    checkbox_checked_image = cv2.imread(r'templates_images\\checkbox_checked.JPG')
    checkbox_unchecked_image = cv2.imread(r'templates_images\\checkbox_unchecked.JPG')

    checked_coord, recognition_result_checked = find_template_on_image(user_mark_checkbox_area_image,checkbox_checked_image)
    unchecked_coord, recognition_result_unchecked = find_template_on_image(user_mark_checkbox_area_image,checkbox_unchecked_image)


    

    if recognition_result_checked and not recognition_result_unchecked: 
        #если галочка точно выставлена
        user_mark_checkbox_coord = convert_to_screen_coordinates(user_mark_checkbox_area,checked_coord)
        print("Пользовательская метка включена")

    elif not recognition_result_checked and recognition_result_unchecked: 
        #если галочка точно не выставлена

        user_mark_checkbox_coord = convert_to_screen_coordinates(user_mark_checkbox_area,unchecked_coord)
        print("Пользовательская метка отключена")

        #ставим галочку
        pyautogui.moveTo(user_mark_checkbox_coord.center.x,
                         user_mark_checkbox_coord.center.y)
        pyautogui.click()

    else:                                                                   
        #ошибка распознавания

        print ("Не удалось однозначно определить состояние чекбокса пользовательской метки")
        exit()

    sleep(3)


    #область изменилась, обновляем область настроек поиска


    search_settings_image = refresh_area_image(search_settings_area)
    


    #Вводим тэг поиска

    #находим область с меткой "Tag"

    tag_label_image = cv2.imread(r'templates_images\\tag_label.JPG')

    tag_label_coord, recognition_result = find_template_on_image(search_settings_image,tag_label_image)

    if not recognition_result:
        print("Не удалось распознать надпись tag ")
        exit()
    
    tag_label_coord = convert_to_screen_coordinates(search_settings_area,tag_label_coord)    

    #выделяем подобласть тэга поиска

    new_area_point1 = Point(x = tag_label_coord.top_left.x,
                            y = tag_label_coord.top_left.y)
    
    new_area_point2 = Point(x = device_area.bottom_right.x,
                            y = tag_label_coord.bottom_right.y)    


    tag_area = build_area_from_points(new_area_point1,new_area_point2)

    tag_search_area_image =  refresh_area_image(tag_area)
    

    #в этой подобласти ищем галку выпадающего списка

    dropdown_list_check_coord, recognition_result = find_template_on_image(tag_search_area_image,dropdown_list_check_image)

    if not recognition_result:
        print("Не удалось распознать галочку выпадающего списка ")
        exit()

    dropdown_list_check_coord = convert_to_screen_coordinates(tag_area,dropdown_list_check_coord) 

    #ищем среднюю точку между меткой "Tag" и галочкой списка

    midpoint_of_dropdown_list = find_midpoint_between_areas(tag_label_coord,dropdown_list_check_coord)

    #тыкаем в эту точку и вставляем текст поиска

    pyautogui.moveTo(midpoint_of_dropdown_list.x,midpoint_of_dropdown_list.y)
    pyautogui.click()
    sleep(1)
    pyperclip.copy("T1_")
    sleep(1)
    keyboard.press_and_release('ctrl + v')
    sleep(1) 


    
 ######## ОБЛАСТЬ НАСТРОЕК ЗАМЕНЫ ##########

    #Настройка устройства замены

    #выделяем область с устройством замены


    #находим метку "Устройство" 
    device_label_image = cv2.imread(r'templates_images\\device_label.JPG')

    device_label_coord, recognition_result = find_template_on_image(replace_settings_image,device_label_image)

    device_label_coord = convert_to_screen_coordinates(replace_settings_area,device_label_coord)


    #выделяем подобласть устройства поиска

    new_area_point1 = Point(x = device_label_coord.bottom_left.x,
                            y = device_label_coord.bottom_left.y)
    
    new_area_point2 = Point(x = replace_settings_area.top_right.x,
                            y = device_label_coord.top_right.y)    


    device_area = build_area_from_points(new_area_point1,new_area_point2)

    device_image =  refresh_area_image(device_area)
    
    

    #в этой подобласти ищем галку выпадающего списка

    dropdown_list_check_coord, recognition_result = find_template_on_image(device_image,dropdown_list_check_image)

    if not recognition_result:
        print("Не удалось распознать галочку выпадающего списка ")
        exit()

    dropdown_list_check_coord = convert_to_screen_coordinates(device_area,dropdown_list_check_coord) 

    

    #ищем среднюю точку между меткой "Устройство" и галочкой списка

    midpoint_of_dropdown_list = find_midpoint_between_areas(device_label_coord,dropdown_list_check_coord)

    #тыкаем в эту точку и выбираем 3й пункт списка

    pyautogui.moveTo(midpoint_of_dropdown_list.x,midpoint_of_dropdown_list.y)
    pyautogui.click()
    sleep(1)
    keyboard.press_and_release('page up')
    sleep(0.5)

    for n in range(2):
        keyboard.press_and_release('down')
        sleep(0.5)

    keyboard.press_and_release('enter')
    pyautogui.moveTo(device_label_coord.center.x,
                     device_label_coord.center.y)
    
    sleep(1)

    #область изменилась, обновляем область настроек замены
    
    replace_settings_image = refresh_area_image(replace_settings_area)

    #Тыкаем галку пользовательская метка

    #находим область с меткой "Пользовательская метка"

    user_mark_label_image = cv2.imread(r'templates_images\\user_mark_label.JPG')

    user_mark_label_coord, recognition_result = find_template_on_image(replace_settings_image,user_mark_label_image)

    if not recognition_result:
        print("Не удалось распознать надпись пользовательская метка ")
        exit()
    
    user_mark_label_coord = convert_to_screen_coordinates(replace_settings_area,user_mark_label_coord) 



    #создаем подобласть для поиска чекбокса 

    #слева от надписи "пользовательская метка" 
    #квадрат со стороной в 2 ширины надписи (относительно средней точки левой стороны)

    label_area_width = user_mark_label_coord.bottom_left.y - user_mark_label_coord.top_left.y


    new_area_point1 = Point(x = user_mark_label_coord.mid_left.x - 2 * label_area_width,
                            y = user_mark_label_coord.mid_left.y + label_area_width)
    
    new_area_point2 = Point(x = user_mark_label_coord.mid_left.x,
                            y = user_mark_label_coord.mid_left.y  - label_area_width)
    

    user_mark_checkbox_area = build_area_from_points(new_area_point1,new_area_point2)



    user_mark_checkbox_area_image = refresh_area_image(user_mark_checkbox_area)

    #ищем на созданной подобласти чекбокс (пустой или чекнутый)

    checkbox_checked_image = cv2.imread(r'templates_images\\checkbox_checked.JPG')
    checkbox_unchecked_image = cv2.imread(r'templates_images\\checkbox_unchecked.JPG')

    checked_coord, recognition_result_checked = find_template_on_image(user_mark_checkbox_area_image,checkbox_checked_image)
    unchecked_coord, recognition_result_unchecked = find_template_on_image(user_mark_checkbox_area_image,checkbox_unchecked_image)


    

    if recognition_result_checked and not recognition_result_unchecked: 
        #если галочка точно выставлена
        user_mark_checkbox_coord = convert_to_screen_coordinates(user_mark_checkbox_area,checked_coord)
        print("Пользовательская метка включена")

    elif not recognition_result_checked and recognition_result_unchecked: 
        #если галочка точно не выставлена

        user_mark_checkbox_coord = convert_to_screen_coordinates(user_mark_checkbox_area,unchecked_coord)
        print("Пользовательская метка отключена")

        #ставим галочку
        pyautogui.moveTo(user_mark_checkbox_coord.center.x,
                         user_mark_checkbox_coord.center.y)
        pyautogui.click()


    else:                                                                   
        #ошибка распознавания

        print ("Не удалось однозначно определить состояние чекбокса пользовательской метки")
        exit()

    sleep(3)

    #область изменилась, обновляем область настроек замены


    replace_settings_image = refresh_area_image(replace_settings_area)

    #Вводим тэг поиска

    #находим область с меткой "Tag"

    tag_label_image = cv2.imread(r'templates_images\\tag_label.JPG')

    tag_label_coord, recognition_result = find_template_on_image(replace_settings_image,tag_label_image)

    if not recognition_result:
        print("Не удалось распознать надпись tag ")
        exit()
    
    tag_label_coord = convert_to_screen_coordinates(replace_settings_area,tag_label_coord)    

    #выделяем подобласть тэга поиска

    new_area_point1 = Point(x = tag_label_coord.top_left.x,
                            y = tag_label_coord.top_left.y)
    
    new_area_point2 = Point(x = device_area.bottom_right.x,
                            y = tag_label_coord.bottom_right.y)    


    tag_area = build_area_from_points(new_area_point1,new_area_point2)


    tag_search_area_image =  refresh_area_image(tag_area)
    

    #в этой подобласти ищем галку выпадающего списка

    dropdown_list_check_coord, recognition_result = find_template_on_image(tag_search_area_image,dropdown_list_check_image)

    if not recognition_result:
        print("Не удалось распознать галочку выпадающего списка ")
        exit()

    dropdown_list_check_coord = convert_to_screen_coordinates(tag_area,dropdown_list_check_coord) 

    #ищем среднюю точку между меткой "Tag" и галочкой списка

    midpoint_of_dropdown_list = find_midpoint_between_areas(tag_label_coord,dropdown_list_check_coord)

    #тыкаем в эту точку и вставляем текст поиска

    pyautogui.moveTo(midpoint_of_dropdown_list.x,midpoint_of_dropdown_list.y)
    pyautogui.click()
    sleep(1)
    pyperclip.copy(f"T{number}_")
    sleep(1)
    keyboard.press_and_release('ctrl + v')
    sleep(1) 

    
    #находим на окне кнопку найти
    template_image = cv2.imread(r'templates_images\\find_button.JPG')

    find_button_coord, recognition_result = find_template_on_image(window_area_image,template_image)

    

    if not recognition_result:
        print("Не удалось распознать кнопку найти")
        exit()

    find_button_coord = convert_to_screen_coordinates(window_area,find_button_coord)    
   
    #тыкаем в кнопку найти
    pyautogui.moveTo(find_button_coord.center.x,
                     find_button_coord.center.y)
    pyautogui.click()

    sleep(3)





    #находим на окне кнопку заменить все
    template_image = cv2.imread(r'templates_images\\replace_all_button.JPG')

    replace_all_button_coord, recognition_result = find_template_on_image(window_area_image,template_image)

    

    if not recognition_result:
        print("Не удалось распознать кнопку заменить все")
        exit()

    replace_all_button_coord = convert_to_screen_coordinates(window_area,replace_all_button_coord)    
   
    #тыкаем в кнопку заменить все
    pyautogui.moveTo(replace_all_button_coord.center.x,
                     replace_all_button_coord.center.y)
    pyautogui.click()

    sleep(3)







#меняет привязки графика на окне
def change_graf_links(number):



    #скриншотим экран
    screenshot_image = np.array(pyautogui.screenshot())



    #находим полосу прокрутки графика
    template_image = cv2.imread(r'templates_images\\graf_scroll_bar.JPG')

    graf_scroll_bar_coord, recognition_result = find_template_on_image(screenshot_image,template_image)

    if not recognition_result:
        print("Не удалось распознать изображение полосы прокрутки графика")
        exit()

    pyautogui.moveTo(graf_scroll_bar_coord.center.x,
                     graf_scroll_bar_coord.center.y)
    
    pyautogui.doubleClick()
    sleep(3)


    
    #ищем окно графика
    window_part_name = "График"
    graf_window,recognition_result = find_window_by_name_part(window_part_name)

    if not recognition_result:
        print(f"Не найдено окно с {window_part_name} в заголовке")
        exit()



    #выдергиваем координаты окна
    graf_window_area = get_window_area_coordinates(graf_window)

    #вырезаем изображение окна
    graf_window_image = refresh_area_image(graf_window_area)


    #находим на окне вкладки,выделяем их область
    template_image = cv2.imread(r'templates_images\\graf_window_tabs_image.JPG')

    graf_window_tabs_coord, recognition_result = find_template_on_image(graf_window_image,template_image)

    graf_window_tabs_coord = convert_to_screen_coordinates(graf_window_area,graf_window_tabs_coord)  

    #вырезаем изображение вкладок
    graf_window_tabs_image = refresh_area_image(graf_window_tabs_coord)

    if not recognition_result:
        print("Не удалось распознать изображение вкладок окна")
        exit()

    #находим на изображении вкладок вкладку "Канал"
    template_image = cv2.imread(r'templates_images\\channel_label.JPG')

    channel_tab_coord, recognition_result = find_template_on_image(graf_window_tabs_image,template_image)

    if not recognition_result:
        print("Не удалось распознать изображение вкладки Канал")
        exit()


    #Находим область вкладки "Канал"
    channel_tab_coord = convert_to_screen_coordinates(graf_window_tabs_coord,channel_tab_coord) 


    #тыкаем в эту вкладку
    pyautogui.moveTo(channel_tab_coord.center.x,
                     channel_tab_coord.center.y)
    pyautogui.click()
    sleep(1)

    #обновляем изображение области окна
    graf_window_image = refresh_area_image(graf_window_area)

    #находим метку "Выборка данных" на окне
    template_image = cv2.imread(r'templates_images\\data_sampling_label.JPG')

    data_sampling_label_coord, recognition_result = find_template_on_image(graf_window_image,template_image)

    if not recognition_result:
        print("Не удалось распознать изображение метки Выборка данных")
        exit()

    data_sampling_label_coord = convert_to_screen_coordinates(graf_window_area,data_sampling_label_coord) 


    
    #находим метки "Канал Параметры пера" на окне
    template_image = cv2.imread(r'templates_images\\channel_and_pen_params_labels.JPG')

    channel_and_pen_params_labels_coord, recognition_result = find_template_on_image(graf_window_image,template_image)

    if not recognition_result:
        print("Не удалось распознать изображение меток Канал Параметры пера")
        exit()

    channel_and_pen_params_labels_coord = convert_to_screen_coordinates(graf_window_area,channel_and_pen_params_labels_coord) 



    #находим область таблицы (между метками)

    new_area_point1 = Point(x = data_sampling_label_coord.bottom_left.x,
                            y = data_sampling_label_coord.bottom_left.y)
    
    new_area_point2 = Point(x = graf_window_area.top_right.x,
                            y = channel_and_pen_params_labels_coord.top_left.y)
    

    table_area = build_area_from_points(new_area_point1,new_area_point2)

    
    #распознаем метку канал в таблице
    template_image = cv2.imread(r'templates_images\\channel_label.JPG')

    table_image = refresh_area_image(table_area)

    table_channel_header_coord, recognition_result = find_template_on_image(table_image,template_image)

    if not recognition_result:
        print("Не удалось распознать изображение метку Канал в таблице")
        exit()

    table_channel_header_coord = convert_to_screen_coordinates(table_area,table_channel_header_coord)

    #перемещаемся на заголовок и тыкаем его
    pyautogui.moveTo(table_channel_header_coord.center.x,
                     table_channel_header_coord.center.y)
    pyautogui.click()
    sleep(1)

    #встаем на первую ячейку первого столбца
    keyboard.press_and_release('down')
    sleep(0.5)

    #пролистываем таблицу на первую строку
    keyboard.press_and_release('home')
    sleep(0.5)

    #начинаем перемещаться по таблице

    #перемещаемся на ячейку вправо и отжимаем галочку
    keyboard.press_and_release('right')
    sleep(0.5)
    keyboard.press_and_release('space')
    sleep(0.5)

    #перемещаемся на нужную строку и активируем галочку



    big_steps_count = (number - 1) // 7
    small_steps_count = (number - 1) % 7


    for i in range(big_steps_count):
        keyboard.press_and_release('page down')
        sleep(0.25)

    for i in range(small_steps_count):
        keyboard.press_and_release('down')
        sleep(0.25)
    
    sleep(0.5)

    keyboard.press_and_release('space')
    sleep(1)


    #обновляем изображение таблицы 
    table_image = refresh_area_image(table_area)

    #ищем активную галочку

    template_image = cv2.imread(r'templates_images\\checkbox_checked.JPG')

    active_checkbox_coord, recognition_result = find_template_on_image(table_image,template_image)

    if not recognition_result:
        print("Не удалось распознать изображение активного чекбокса в таблице")
        exit()

    active_checkbox_coord = convert_to_screen_coordinates(table_area,active_checkbox_coord)


    #создаем новую область справа от галочки (размером с галочку)

    new_area_width = active_checkbox_coord.top_right.x - active_checkbox_coord.top_left.x
    new_area_height = active_checkbox_coord.bottom_right.y - active_checkbox_coord.top_right.y

    new_area_point1 = Point(x = active_checkbox_coord.top_right.x,
                            y = active_checkbox_coord.top_right.y)
    

    new_area_point2 = Point(x = active_checkbox_coord.top_right.x + new_area_width,
                            y = active_checkbox_coord.top_right.y + new_area_height)
    
    click_area = build_area_from_points(new_area_point1,new_area_point2)

    #тыкаем в эту область чтобы обновить цвет
    pyautogui.moveTo(click_area.center.x,
                     click_area.center.y)
    pyautogui.click()
    sleep(1)



    #выделяем подобласть ниже метки "параметры пера"
    new_area_point1 = Point(x = channel_and_pen_params_labels_coord.bottom_left.x,
                            y = channel_and_pen_params_labels_coord.bottom_left.y)

    new_area_point2 = Point(x = graf_window_area.bottom_right.x,
                            y = graf_window_area.bottom_right.y)


    color_area = build_area_from_points(new_area_point1,new_area_point2)


    #вытаскиваем изображение созданной области
    color_area_image = refresh_area_image(color_area)

    #ищем метку "Цвет"
    
    template_image = cv2.imread(r'templates_images\\color_label.JPG')

    color_label_coord, recognition_result = find_template_on_image(color_area_image,template_image)

    if not recognition_result:
        print("Не удалось распознать изображение метки Цвет")
        exit()

    color_label_coord = convert_to_screen_coordinates(color_area,color_label_coord)

    #создаем справа от метки область для клика по элементу выбора цвета(размером с метку)

    new_area_width = color_label_coord.top_right.x - color_label_coord.top_left.x
    new_area_height = color_label_coord.bottom_right.y - color_label_coord.top_right.y


    new_area_point1 = Point(x = color_label_coord.top_right.x,
                            y = color_label_coord.top_right.y)
    
    new_area_point2 = Point(x = color_label_coord.top_right.x + new_area_width,
                            y = color_label_coord.top_right.y + new_area_height)
    

    click_area = build_area_from_points(new_area_point1,new_area_point2)


    #тыкаем в выделенную область
    pyautogui.moveTo(click_area.center.x,
                     click_area.center.y)
    pyautogui.click()

    sleep(1)

    

    #обновляем изображение 
    color_area_image = refresh_area_image(color_area)


    #ищем палитру
    
    template_image = cv2.imread(r'templates_images\\color_palette.JPG')

    color_palette_coord, recognition_result = find_template_on_image(color_area_image,template_image)

    if not recognition_result:
        print("Не удалось распознать палитру цветов")
        exit()

    color_palette_coord = convert_to_screen_coordinates(color_area,color_palette_coord)


    #вычисляем размер квадратика элемента цвета
    temp_size = (color_palette_coord.mid_left.y - color_palette_coord.top_left.y) // 2 


    #создаем область относительно центра палитры, размером 3*1 квадратик
    new_area_point1 = Point(x = color_palette_coord.center.x,
                            y = color_palette_coord.center.y)
    
    new_area_point2 = Point(x = color_palette_coord.center.x + 3*temp_size,
                            y = color_palette_coord.center.y - temp_size)
    
    
    click_area = build_area_from_points(new_area_point1,new_area_point2)


    #тыкаем в выделенную область
    pyautogui.moveTo(click_area.center.x,
                     click_area.center.y)
    pyautogui.click()

    sleep(1)


    #обновляем изображение 
    color_area_image = refresh_area_image(color_area)


    #создаем временную область в левой половине для поиска метки минимальный

    new_area_point1 = Point(x = color_area.top_left.x,
                            y = color_area.top_left.y)
    
    new_area_point2 = Point(x = color_area.mid_bottom.x,
                            y = color_area.mid_bottom.y)
    
    half_color_area = build_area_from_points(new_area_point1,new_area_point2)
    

    half_color_area_image = refresh_area_image(half_color_area)


    #ищем метку "Минимальный"

    template_image = cv2.imread(r'templates_images\\min_label.JPG')

    min_label_coord, recognition_result = find_template_on_image(half_color_area_image,template_image)

    if not recognition_result:
        print("Не удалось распознать метку Минимальный")
        exit()

    
    
    min_label_coord = convert_to_screen_coordinates(half_color_area,min_label_coord)



    #создаем справа от метки область для клика по полю текста (размером с метку)

    new_area_width = min_label_coord.top_right.x - min_label_coord.top_left.x
    new_area_height = min_label_coord.bottom_right.y - min_label_coord.top_right.y


    new_area_point1 = Point(x = min_label_coord.top_right.x,
                            y = min_label_coord.top_right.y)
    
    new_area_point2 = Point(x = min_label_coord.top_right.x + new_area_width,
                            y = min_label_coord.top_right.y + new_area_height)
    

    click_area = build_area_from_points(new_area_point1,new_area_point2)


    #тыкаем по полю и вводим нижний предел
    pyperclip.copy("0")

    pyautogui.moveTo(x = click_area.center.x,
                     y = click_area.center.y)
    
    pyautogui.doubleClick()
    sleep(1)

    
    keyboard.press_and_release('backspace')
    sleep(1)
    keyboard.press_and_release('ctrl+v')
    sleep(1)






    #создаем временную область в правой половине для поиска метки минимальный

    new_area_point1 = Point(x = min_label_coord.bottom_right.x,
                            y = color_area.mid_top.y)
    
    new_area_point2 = Point(x = color_area.bottom_right.x,
                            y = color_area.bottom_right.y)
    
    half_color_area = build_area_from_points(new_area_point1,new_area_point2)
    

    half_color_area_image = refresh_area_image(half_color_area)

    #ищем метку "Максимальный"

    template_image = cv2.imread(r'templates_images\\max_label.JPG')

    max_label_coord, recognition_result = find_template_on_image(half_color_area_image,template_image)

    if not recognition_result:
        print("Не удалось распознать метку Максимальный")
        exit()

    max_label_coord = convert_to_screen_coordinates(half_color_area,max_label_coord)

    #создаем справа от метки область для клика по полю текста (размером с метку)

    new_area_width = max_label_coord.top_right.x - max_label_coord.top_left.x
    new_area_height = max_label_coord.bottom_right.y - max_label_coord.top_right.y


    new_area_point1 = Point(x = max_label_coord.top_right.x,
                            y = max_label_coord.top_right.y)
    
    new_area_point2 = Point(x = max_label_coord.top_right.x + new_area_width,
                            y = max_label_coord.top_right.y + new_area_height)
    

    click_area = build_area_from_points(new_area_point1,new_area_point2)


    #тыкаем по полю и вводим нижний предел
    pyperclip.copy("40")

    pyautogui.moveTo(x = click_area.center.x,
                     y= click_area.center.y)
    
    pyautogui.doubleClick()
    sleep(1)

    
    keyboard.press_and_release('backspace')
    sleep(1)
    keyboard.press_and_release('ctrl+v')
    sleep(1)




    #ищем кнопку применить
    template_image = cv2.imread(r'templates_images\\apply_button.jpg')

    apply_button_coord, recognition_result = find_template_on_image(color_area_image,template_image)

    if not recognition_result:
        print("Не удалось распознать изображение кнопки применить")
        exit()

    apply_button_coord = convert_to_screen_coordinates(color_area,apply_button_coord)


    #тыкаем в кнопку применить
    pyautogui.moveTo(apply_button_coord.center.x, 
                     apply_button_coord.center.y)
    pyautogui.click()

    sleep(1)





    #находим на изображении вкладок вкладку "Y шкала"
    template_image = cv2.imread(r'templates_images\\Y_scale_label.JPG')

    Y_scale_tab_coord, recognition_result = find_template_on_image(graf_window_tabs_image,template_image)

    if not recognition_result:
        print("Не удалось распознать изображение вкладки Y шкала")
        exit()


    #Находим область вкладки "Канал"
    Y_scale_tab_coord = convert_to_screen_coordinates(graf_window_tabs_coord,Y_scale_tab_coord) 


    #тыкаем в эту вкладку
    pyautogui.moveTo(Y_scale_tab_coord.center.x,
                     Y_scale_tab_coord.center.y)
    pyautogui.click()
    sleep(1)





    #распознаем метку канал в таблице
    template_image = cv2.imread(r'templates_images\\channel_label.JPG')

    table_image = refresh_area_image(table_area)

    table_channel_header_coord, recognition_result = find_template_on_image(table_image,template_image)

    if not recognition_result:
        print("Не удалось распознать изображение метку Канал в таблице")
        exit()

    table_channel_header_coord = convert_to_screen_coordinates(table_area,table_channel_header_coord)

    #перемещаемся на заголовок и тыкаем его
    pyautogui.moveTo(table_channel_header_coord.center.x,
                     table_channel_header_coord.center.y)
    pyautogui.click()
    sleep(1)


    #встаем на первую ячейку первого столбца
    keyboard.press_and_release('down')
    sleep(0.5)

    #пролистываем таблицу на первую строку
    keyboard.press_and_release('home')
    sleep(0.5)

    #начинаем перемещаться по таблице

    #перемещаемся на нужную строку

    big_steps_count = (number - 1) // 7
    small_steps_count = (number - 1) % 7


    for i in range(big_steps_count):
        keyboard.press_and_release('page down')
        sleep(0.25)

    for i in range(small_steps_count):
        keyboard.press_and_release('down')
        sleep(0.25)
    sleep(0.5)

    #перемещаемся в 4 колонку таблицы
    for i in range(4):
        keyboard.press_and_release('right')
        sleep(0.25)
    
    #вызываем выпадающий список
    keyboard.press_and_release('alt+down')
    sleep(1)

    #встаем на первый пункт
    keyboard.press_and_release('page up')
    sleep(1)


    #выбираем второй пункт
    keyboard.press_and_release('down')
    sleep(1)
    keyboard.press_and_release('enter')
    sleep(1)



    #тыкаем в кнопку применить
    pyautogui.moveTo(apply_button_coord.center.x, 
                     apply_button_coord.center.y)
    pyautogui.click()

    sleep(1)



    #тыкаем на кнопку ОК


    template_image = cv2.imread(r'templates_images\\OK_button.jpg')

    ok_button_coord, recognition_result = find_template_on_image(color_area_image,template_image)

    if not recognition_result:
        print("Не распознана кнопка ОК")
        exit()

    ok_button_coord = convert_to_screen_coordinates(color_area,ok_button_coord)

    pyautogui.moveTo(ok_button_coord.center.x, 
                     ok_button_coord.center.y)
    pyautogui.click()
    sleep(1)
    






def close_current_window():

    #тыкаем в крестик закрытия окна 
    сlose_button_coord , recognition_result = find_template_on_screen(r'templates_images\\close_window_button.JPG') 

    if not recognition_result:
        print("Не удалось распознать крестик закрытия окна")
        exit()

    pyautogui.moveTo(сlose_button_coord.center.x,
                    сlose_button_coord.center.y)
    pyautogui.click()
    sleep(1)



                   


  
    





def main():

    
    with open("config.txt","r") as text:
        json_config = json.load(text)



    from_number = int(json_config["from_number"])
    to_number = int(json_config["to_number"]) + 1

    window_part_name = "EasyBuilder"

    #ищем окно билдера
    EasyBuilder_window,recognition_result = find_window_by_name_part(window_part_name)

    if not recognition_result:
        print(f"Не найдено окно с {window_part_name} в заголовке")
        exit()

    #активируем окно билдера
    focus_on_window(EasyBuilder_window)
    sleep(1)



    #выставляем масштаб на 100 проц
    pyautogui.hotkey('ctrl', '0')

    #центрируем окно
    pyautogui.press('home')

    

    
    


    for current_sensor_number in range(from_number,to_number): 

        #открываем окошко нужного трансформатора
        find_and_open_window_in_project_tree(current_sensor_number)

        #переименовываем заголовок
        rename_current_window_header(current_sensor_number)

        #вызываем окно автозамены
        find_replace_button_coord , recognition_result = find_template_on_screen(r'templates_images\\find_replace_button.JPG') 

        if not recognition_result:
            print("Не удалось распознать кнопку поиска/замены")
            exit()

        pyautogui.moveTo(find_replace_button_coord.center.x,
                        find_replace_button_coord.center.y)
        pyautogui.click()
        sleep(2)

        change_Local_HMI_links(current_sensor_number)
        change_MB_links_words(current_sensor_number)
        change_MB_links_bits(current_sensor_number)
        

        #закрываем окно автозамены
        exit_button_coord , recognition_result = find_template_on_screen(r'templates_images\\exit_button.JPG') 

        if not recognition_result:
            print("Не удалось распознать кнопку выход")
            exit()

        pyautogui.moveTo(exit_button_coord.center.x,
                    exit_button_coord.center.y)
        pyautogui.click()
        sleep(1)



        change_graf_links(current_sensor_number)




        #закрываем окошко
        close_current_window()


    

#вызываем
main()