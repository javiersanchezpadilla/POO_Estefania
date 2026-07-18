class ElectronicDevice:

    def __init__(self, brand, model, serial_number, device_status='off'):
        self.brand = brand
        self.model = model
        self.serial_number = serial_number
        self.device_status = device_status

    def turn_on(self):
        self.device_status = 'on'
        print('The device is:', self.device_status)

    def turn_off(self):
        self.device_status = 'off'
        print('The device is:', self.device_status)


class Computer(ElectronicDevice):

    def __init__(self, brand, model, serial_number, processor, ram_memory, 
                 operating_system):
        ElectronicDevice.__init__(self, brand, model, serial_number)
        self.processor = processor 
        self.ram_memory =ram_memory
        self.operating_system = operating_system

    def checking_memory(self):
        print("Checking memory status ...")


class TV(ElectronicDevice):
     
    def __init__(self, brand, model, serial_number, type_screen, resolution, size):
        ElectronicDevice.__init__(self, brand, model, serial_number)
        self.type_screen = type_screen
        self.resolution = resolution
        self.size = size

    def change_channel(self):
        print('Changing channel')

    def turn_up_volume(self):
        print('Turning up the volume on the television')
    
    def lower_the_volumen(self):
        print('Lowering the voume on the television')


class Desktop(Computer):

    def __init__(self, brand, model, serial_number, processor, ram_memory, 
                 operating_system, motherboard, has_video_camera=False):
        Computer.__init__(brand, model, serial_number, processor, ram_memory, 
                          operating_system)
        self.motherboard = motherboard
        self.has_video_camera = has_video_camera

    def connect_display(self):
        print('The screen has been connected to the computer')

    def disconnect_display(self):
        print('the screen has been connected to the computer')


class Laptop(Computer):

    def __init__(self, brand, model, serial_number, processor, ram_memory,
                  operating_system, screen_size, width, length, weight, has_touchscreen=False):
        Computer.__init__(self, brand, model, serial_number, processor, 
                          ram_memory, operating_system)
        self.screen_size = screen_size
        self.width = width
        self.length = length
        self.weight = weight
        self.has_touchscreen = has_touchscreen
        
    def run_program(self):
        print('runnign a program')

    def run_command(self):
        print('running a program')


my_laptop = Laptop('Sony', 1234566, 'Intel 4', 32, 'Ubuntu Linux', 13,  28.6, 18, 450, True)
print('*************')
print('* My Laptop *')
print('*************')
print(my_laptop.brand)
print(my_laptop.device_status)
print(my_laptop.has_touchscreen)
print(my_laptop.length)
print(my_laptop.operating_system)
print(my_laptop.processor)
print(my_laptop.weight)
my_laptop.turn_on()
my_laptop.checking_memory()
my_laptop.run_program()


my_tv = TV('LG', 'ST400', 123123123, 'LED', '8K', 42)
print('\n*************')
print('*  My TV   **')
print('*************')
print(my_tv.brand)
print(my_tv.device_status)
print(my_tv.model)
print(my_tv.resolution)
print(my_tv.serial_number)
print(my_tv.type_screen)
my_tv.turn_on()
my_tv.change_channel()
my_tv.lower_the_volumen

