from math import sqrt
class Opration :
    def __init__(self , number) :
        self.__number = number
        self.set_amount_number ( self.__number )
    def set_amount_number ( self , amount ) :
         if amount == 1 or amount == 2 :
            self.__number = amount
            return self.__number
         else :
              raise ValueError ( "just enter 1 or 2" )
    def get_number ( self ) :
        while True : 
            try : 
                match self.__number :
                    case 2 :
                        x1 = float ( input ( "enter number one: " ) )
                        x2 = float ( input ( "enter number two: " ) )
                        return x1 ,x2
                    case 1 :
                        x1 = float ( input ( "enter number: " ) ) 
                        return x1 
                    case _ :
                        print ( "value not corect" )
            except ValueError :
                print ( "plese enter number not (a,b,c,...)" )
class Basic_Calculator ( Opration ) :
    def addition ( self ) : 
        """ تابع برای مجموع گرفتن دو عدد است """
        try :
            x1 ,x2 = self.get_number ( )
        except TypeError :
            print ( "plese enter number not (a,b,c,...)" )
        else :
            result = ( x1 , "+" , x2 , float ( x1 ) + float ( x2 ) )
            return result 
    def subtraction ( self ) :
        """ تابع برای منها کردن """
        try :
            x1 ,x2 = self.get_number ( )
        except ValueError :
                    print ( "plese enter number not (a,b,c,...)" )
        else : 
            result = ( x1 , "-" , x2 , float ( x1 ) - float ( x2 ) )
            return result 
    def multiplication ( self ) :
        """ تابع برای ضرب کردن """
        try :
            x1 ,x2 = self.get_number ( )
        except ValueError :
            print ( "plese enter number not (a,b,c,...)" )    
        else :
            result = ( x1 , "*" , x2 , float ( x1 ) * float ( x2 ) )
            return result
    def division ( self ) :
        """ تابع برای تقسم کردن """
        try :
            x1 ,x2 = self.get_number ( )
            result = ( x1 , "/" , x2 , float ( x1 ) / float ( x2 ) )
        except ValueError :
                print ( "plese enter number not (a,b,c,...)" )
        except ZeroDivisionError :
                result = ( x1 , "/" , 0 , 0 )
        else :
                return result 
        return result
    def power ( self ) :
        """ تابع برای به توان رساندن یعنی هم عدد و هم توان را میتوان مشخص کرد """
        try :
            x1 ,x2 = self.get_number ( )
        except ValueError :
            print ( "plese enter number not (a,b,c,...)" )
        else :
            result = ( x1 , "^" , x2 , float ( x1 ) ** float ( x2 ) )
            return result
class Pro_Calculator ( Basic_Calculator ) :
    def square_root ( self ) :
        """ این تابع برای گرفتن رادیکال است """
        try :
            x1 = self.get_number ( )
        except ValueError :
                print ( "plese enter number not (a,b,c,...)" )
        else :
            result = ( x1 , "**" , None , sqrt ( float ( x1 ) ) )    
            return result
    def absolute_value ( self ) :
        """ این تابع برای گرفتن قدر مطلق است """
        try :
            x1 = self.get_number ( )
        except ValueError :
            print ( "plese enter number not (a,b,c,...)" )
        else :
            result = ( x1 , "||" , None , abs ( float ( x1 ) ) )
            return result
    def remaining ( self ) :
        """ این تابع برای گرفتن باقی مانده یک تقسیم است """
        try :
            x1 ,x2 = self.get_number ( )
        except ValueError :
                print ( "plese enter number not (a,b,c,...)" )
        else :
            result = ( x1 , "//" , x2 , float ( x1 ) % float ( x2 ) )
            return result
    def percentage ( self ) :
        """ این تابع برای گرفتن x درصد از یک عدد است (x یعنی به عدد دلخواه) """
        try :
            x1 ,per = self.get_number ( )
        except ValueError :
                print ( "plese enter number not (a,b,c,...)" )
        else :
            result = ( x1 , "%" , per , ( float ( x1 ) * float ( per ) ) / 100 )
            return result
