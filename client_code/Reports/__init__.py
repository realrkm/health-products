from ._anvil_designer import ReportsTemplate
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from ..ProductsReport import ProductsReport
from ..SalesReport import SalesReport
from .. import ReportsNavigation

class Reports(ReportsTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    ReportsNavigation.home_form = self

  def load_component(self, cmpt):
    self.content_panel.clear()
    self.content_panel.add_component(cmpt)
    
    # Now refresh the page
    self.refresh_data_bindings()

  
  def button_products_click(self, **event_args):
    #Change form title 
    self.label_report.text = "View Products Report"
    
    ReportsNavigation.go_Products()
    
    #Now hide sidebar after clicking button. 
    #Additional function in standard-page.html
    self.call_js('hideSidebarIfModal')  
  
  def button_sales_click(self, **event_args):
    #Change form title 
    self.label_report.text = "View Sales Report"
    
    ReportsNavigation.go_Sales()  
    
    #Now hide sidebar after clicking button. 
    #Additional function in standard-page.html
    self.call_js('hideSidebarIfModal')  
  
  
  def button_back_click(self, **event_args):
    
    open_form('Main')
    
    

