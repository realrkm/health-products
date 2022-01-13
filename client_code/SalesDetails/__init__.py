from ._anvil_designer import SalesDetailsTemplate
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class SalesDetails(SalesDetailsTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    self.drop_down_product.items= anvil.server.call('BoughtProducts')

  def button_close_click(self, **event_args):
    open_form('Main')
