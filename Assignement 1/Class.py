class Smartphone:
    """Base class representing a generic smartphone"""
    
    def __init__(self, brand, model, storage, color, price):
        self._brand = brand  # Encapsulated attribute
        self._model = model  # Encapsulated attribute
        self._storage = storage  # Encapsulated attribute (in GB)
        self.color = color
        self.price = price
        self._power_on = False  # Encapsulated attribute
        self._battery_level = 100  # Encapsulated attribute
        
    # Getter methods for encapsulated attributes
    def get_brand(self):
        return self._brand
        
    def get_model(self):
        return self._model
        
    def get_storage(self):
        return self._storage
        
    def get_battery_level(self):
        return self._battery_level
        
    def power_on(self):
        if not self._power_on:
            self._power_on = True
            return f"{self._brand} {self._model} is now powered on."
        return f"{self._brand} {self._model} is already on."
        
    def power_off(self):
        if self._power_on:
            self._power_on = False
            return f"{self._brand} {self._model} is now powered off."
        return f"{self._brand} {self._model} is already off."
        
    def make_call(self, number):
        if self._power_on:
            return f"Calling {number} from {self._brand} {self._model}."
        return "Cannot make call. Phone is powered off."
        
    def send_message(self, number, message):
        if self._power_on:
            return f"Sending message to {number}: '{message}'"
        return "Cannot send message. Phone is powered off."
        
    def use_battery(self, amount):
        if self._power_on:
            self._battery_level = max(0, self._battery_level - amount)
            return f"Battery level: {self._battery_level}%"
        return "Phone is powered off. Battery not in use."
        
    def charge(self):
        self._battery_level = 100
        return f"{self._brand} {self._model} is fully charged."
        
    def get_info(self):
        return (f"Brand: {self._brand}, Model: {self._model}, "
                f"Storage: {self._storage}GB, Color: {self.color}, "
                f"Price: ${self.price}, Battery: {self._battery_level}%")
                
    # Special method for string representation
    def __str__(self):
        return f"{self._brand} {self._model} ({self.color})"


class GamingPhone(Smartphone):
    """A specialized smartphone for gaming with enhanced features"""
    
    def __init__(self, brand, model, storage, color, price, gpu, cooling_system, refresh_rate):
        super().__init__(brand, model, storage, color, price)
        self.gpu = gpu
        self.cooling_system = cooling_system
        self.refresh_rate = refresh_rate  # in Hz
        self._game_mode = False  # Encapsulated attribute
        
    def enable_game_mode(self):
        self._game_mode = True
        return f"Game mode enabled on {self._brand} {self._model}. {self.cooling_system} activated."
        
    def disable_game_mode(self):
        self._game_mode = False
        return "Game mode disabled."
        
    def play_game(self, game_name):
        if self._power_on:
            battery_usage = 5 if not self._game_mode else 3
            battery_status = self.use_battery(battery_usage)
            return (f"Playing {game_name} on {self._brand} {self._model} "
                    f"at {self.refresh_rate}Hz. {battery_status}")
        return "Cannot play game. Phone is powered off."
        
    # Overriding the get_info method (polymorphism)
    def get_info(self):
        base_info = super().get_info()
        return (f"{base_info}, GPU: {self.gpu}, "
                f"Cooling: {self.cooling_system}, Refresh Rate: {self.refresh_rate}Hz")


class CameraPhone(Smartphone):
    """A specialized smartphone with advanced camera features"""
    
    def __init__(self, brand, model, storage, color, price, main_camera, zoom_camera, front_camera):
        super().__init__(brand, model, storage, color, price)
        self.main_camera = main_camera  # in MP
        self.zoom_camera = zoom_camera  # in MP
        self.front_camera = front_camera  # in MP
        self._night_mode = False  # Encapsulated attribute
        
    def enable_night_mode(self):
        self._night_mode = True
        return "Night mode enabled for better low-light photography."
        
    def disable_night_mode(self):
        self._night_mode = False
        return "Night mode disabled."
        
    def take_photo(self, mode="standard"):
        if self._power_on:
            battery_usage = 2
            battery_status = self.use_battery(battery_usage)
            if mode == "night" and self._night_mode:
                return (f"Taking night photo with {self.main_camera}MP main camera. "
                        f"{battery_status}")
            elif mode == "zoom":
                return (f"Taking zoomed photo with {self.zoom_camera}MP zoom camera. "
                        f"{battery_status}")
            elif mode == "selfie":
                return (f"Taking selfie with {self.front_camera}MP front camera. "
                        f"{battery_status}")
            else:
                return (f"Taking photo with {self.main_camera}MP main camera. "
                        f"{battery_status}")
        return "Cannot take photo. Phone is powered off."
        
    # Overriding the get_info method (polymorphism)
    def get_info(self):
        base_info = super().get_info()
        return (f"{base_info}, Main Camera: {self.main_camera}MP, "
                f"Zoom Camera: {self.zoom_camera}MP, Front Camera: {self.front_camera}MP")


# Demonstration of the classes
if __name__ == "__main__":
    # Create some smartphone objects
    print("=== SMARTPHONE SHOWCASE ===\n")
    
    # Regular smartphone
    phone1 = Smartphone("Apple", "iPhone 14", 128, "Midnight", 999)
    print(phone1.get_info())
    print(phone1.power_on())
    print(phone1.make_call("555-1234"))
    print(phone1.send_message("555-5678", "Hello there!"))
    print(phone1.use_battery(10))
    print(phone1.charge())
    print(phone1.power_off())
    print()
    
    # Gaming phone
    gaming_phone = GamingPhone("ASUS", "ROG Phone 6", 256, "Black", 1299, 
                              "Adreno 730", "Vapor Chamber Cooling", 165)
    print(gaming_phone.get_info())
    print(gaming_phone.power_on())
    print(gaming_phone.enable_game_mode())
    print(gaming_phone.play_game("Genshin Impact"))
    print(gaming_phone.disable_game_mode())
    print(gaming_phone.power_off())
    print()
    
    # Camera phone
    camera_phone = CameraPhone("Samsung", "Galaxy S23 Ultra", 512, "Phantom Black", 1199, 
                              200, 100, 40)
    print(camera_phone.get_info())
    print(camera_phone.power_on())
    print(camera_phone.enable_night_mode())
    print(camera_phone.take_photo("night"))
    print(camera_phone.take_photo("selfie"))
    print(camera_phone.disable_night_mode())
    print(camera_phone.power_off())
    print()
    
    # Demonstrating polymorphism
    print("=== POLYMORPHISM DEMONSTRATION ===")
    phones = [phone1, gaming_phone, camera_phone]
    
    for phone in phones:
        print(phone.get_info())
        print()