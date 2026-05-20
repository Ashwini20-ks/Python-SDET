#abstraction ====
from abc import ABC , abstractmethod
#abstract class
class Browser(ABC):
    @abstractmethod
    def launch(self):
     pass
#child class1
class chromeBrowser(Browser):
   def launch(self):
      print("launching chrome browser")
#child class 2
class fireboxBrowser(Browser):
   def launch(self):
      print("launching firebox browser")

chrome = chromeBrowser()
firebox = fireboxBrowser()

chrome.launch()
firebox.launch()

    