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
    window_number = 200 + number
    search_text = f"{window_number} :"


    #находим надпись "Дерево окон"
    windows_tree_header_coord, recognition_result = find_template_on_screen(r'templates_images\\windows_tree_header.JPG') 

    if not recognition_result:
        print("Не распознана надпись дерево окон")
        exit()

    windows_tree_header_shape_y = windows_tree_header_coord.bottom_left.y - windows_tree_header_coord.top_left.y

    #для попадания в строку поиска
    #создаем еще такую область ниже надписи, двойной высоты 
    new_area_point1 = Point(x = windows_tree_header_coord.bottom_left.x,
                            y = windows_tree_header_coord.bottom_left.y + windows_tree_header_shape_y)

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
    pyperclip.copy(f"Линия обогрева №{number}")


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

    for n in range(1):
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
    pyperclip.copy("line_1_")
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

    for n in range(1):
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
    pyperclip.copy(f"line_{number}_")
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

    sleep(5)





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

    sleep(10)


    #выскакивает окошко с предупреждением - закрываем его
    #не выскакивает - просто продолжаем
    window_area_image = refresh_area_image(window_area)

    #template_image = cv2.imread(r'templates_images\\warning_icon.JPG')

    #_, recognition_result = find_template_on_image(window_area_image,template_image)

    _, recognition_result = find_template_on_screen(r'templates_images\\warning_icon.JPG')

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

    for n in range(1):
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
    pyperclip.copy("line_1_")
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

    for n in range(1):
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
    pyperclip.copy(f"line_{number}_")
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

    sleep(5)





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

    sleep(10)




    #выскакивает окошко с предупреждением - закрываем его
    #не выскакивает - просто продолжаем
    window_area_image = refresh_area_image(window_area)

    #template_image = cv2.imread(r'templates_images\\warning_icon.JPG')

    #_, recognition_result = find_template_on_image(window_area_image,template_image)

    _, recognition_result = find_template_on_screen(r'templates_images\\warning_icon.JPG')

    if recognition_result: 
        print("Найдено окно предупреждения")

        keyboard.press_and_release('esc')
        sleep(2)

        window_area_image = refresh_area_image(window_area)
    else:
        print("Не найдено окно предупреждения")









 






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

    

    
    


    for line_number in range(from_number,to_number): 

        #открываем окошко нужного трансформатора
        find_and_open_window_in_project_tree(line_number)

        #переименовываем заголовок
        rename_current_window_header(line_number)

        #вызываем окно автозамены
        find_replace_button_coord , recognition_result = find_template_on_screen(r'templates_images\\find_replace_button.JPG') 

        if not recognition_result:
            print("Не удалось распознать кнопку поиска/замены")
            exit()

        pyautogui.moveTo(find_replace_button_coord.center.x,
                        find_replace_button_coord.center.y)
        pyautogui.click()
        sleep(2)

        change_MB_links_words(line_number)
        change_MB_links_bits(line_number)
        

        #закрываем окно автозамены
        exit_button_coord , recognition_result = find_template_on_screen(r'templates_images\\exit_button.JPG') 

        if not recognition_result:
            print("Не удалось распознать кнопку выход")
            exit()

        pyautogui.moveTo(exit_button_coord.center.x,
                    exit_button_coord.center.y)
        pyautogui.click()
        sleep(1)




        #закрываем окошко
        close_current_window()


    

#вызываем
main()