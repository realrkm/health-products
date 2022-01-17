from ._anvil_designer import Form1Template
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class Form1(Form1Template):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    #self.drop_down_product.items = [(row['Product'], row ) for row in anvil.server.call('boughtProducts')]
    self.repeating_panel_1.items = anvil.server.call('fetchSales')
    
    self.refresh()
    
  def refresh(self, **event_args):
    self.set_event_handler("x-refresh", self.refresh)
    
  def button_close_click(self, **event_args):
    open_form('Main')
  