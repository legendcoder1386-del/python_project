import json as j
import os
import openpyxl as exl
class File_History ( ) :
    def __init__(self):
        try :
            self.__history = exl.Workbook ( )
        except FileNotFoundError :
            self.__history = exl.Workbook ( )
            all_opratin = None
            self.save_history ( all_opratin )
    def export_file ( self , data ) :
        try :
            file_name = input ( "enter pach or name file: " )
            if file_name == "history" :
                print ( "you can't chose this name" )
            else :
                file_format = input ( "select format file \njson \ntext\n:" )
                match file_format :
                    case "json" :
                        file_name += ".json"
                        if os.path.exists ( file_name ) :
                            print ( "file exists try another name" )
                        else :
                            with open ( file_name , "a" ) as file :
                                for select_index in data :
                                    j.dump ( select_index , file )
                                    file.write ( "\n" )
                    case "text" :
                        file_name += ".txt"
                        if os.path.exists ( file_name ) :
                            print ( "file exists try another name" )
                        else :
                            for select_index in data :
                                with open ( file_name , "a" ) as file :
                                    file.write ( str ( select_index ) )
                                    file.write ( "\n" )
                    case _:
                        print ( f"there is not format with {file_format} " )
        except PermissionError :
            print ( "This file lacks the necessary permissions to perform the operation; please grant the required access or close the file if it is being used by another program." )
    def save_history ( self , data ) :
        try :
            sheet = self.__history.active
            sheet ["A1"] = "number 1"
            sheet ["B1"] = "operation"
            sheet ["C1"] = "number 2"
            sheet ["D1"] = "result"
            if data is None:
                self.__history.save ( "history.xlsx" )
            else :
                for number_raw , cloum in enumerate ( data , start=2 ) :
                    for number_cloum , raw in enumerate ( cloum , start= 1 ) :
                        sheet.cell ( row= number_raw , column= number_cloum ).value = raw
                self.__history.save ( "history.xlsx" )
        except PermissionError :
            print ( "This file lacks the necessary permissions to perform the operation; please grant the required access or close the file if it is being used by another program." )
    def load_history ( self ) :
        try :
            list_history = [ ]
            sheet = exl.load_workbook( "history.xlsx" ).active
            for all_data in sheet.iter_rows ( values_only= True ) :
                list_history.append ( all_data )
            if list_history  != [] :
                del ( list_history [0] )
        except PermissionError :
            print ( "This file lacks the necessary permissions to perform the operation; please grant the required access or close the file if it is being used by another program." )
        else :
            return list_history
    def clear_history ( self ) :
        history = exl.load_workbook( "history.xlsx" )
        sheet = history.active
        sheet.delete_rows ( 2 , sheet.max_row )
        history.save ( "history.xlsx" )
        print ( "clear successful" )
    def search_histroy ( self , data ) :
        sheet = exl.load_workbook( "history.xlsx" ).active
        for i , row in enumerate ( sheet.iter_rows ( values_only= True ) , start= 1 ) :
            if i == 1 :
                continue
            if str( data ) in str ( row [0:] ) :
                if row [ 1 ] == "||" :
                    print ( f"|{row[0]}| = {row[3]}" )
                elif row [ 1 ] == "**" :
                    print ( f"sqrt {row[0]} = {row[3]}" )
                else :
                    print ( f"{row[0]} {row[1]} {row[2]} = {row[3]}" )