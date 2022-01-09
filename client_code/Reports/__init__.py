from ._anvil_designer import ReportsTemplate
from anvil import *
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from ..ProductsReport import ProductsReport
from ..SalesReport import SalesReport

class Reports(ReportsTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.

  def button_products_click(self, **event_args):
    
    

