from ._anvil_designer import MainTemplate
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.js


class Main(MainTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    anvil.js.call('replaceBanner')
    
    while anvil.users.get_user() is None:
     anvil.users.login_with_form()
      
    self.refresh()
  
  def refresh(self, **event_args):
    self.set_event_handler("x-refresh", self.refresh)
    

  def button_products_click(self, **event_args):
    open_form('ProductDetails')
    
    
  def button_sales_click(self, **event_args):
    open_form('SalesDetails')

    
  def button_purchase_click(self, **event_args):
    open_form('PurchaseProduct')

    
  def button_reports_click(self, **event_args):
    open_form('ProductsReport')

  def button_logout_click(self, **event_args):  
    open_form('LogoutBackground')
    anvil.users.logout()
    self.__init__()
    open_form('Main')
    

  def linkVideoTutorial_click(self, **event_args):
    self.linkVideoTutorial.url = "https://drive.google.com/file/d/1kQLaAcx4Dx_DhcDHY8rbbVQmg-jxC7eq/view"

  
