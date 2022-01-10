from ._anvil_designer import ProductDetailsTemplate
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class ProductDetails(ProductDetailsTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
   

  def button_close_click(self, **event_args):
   open_form('Main')

  def button_save_click(self, **event_args):
    product = self.text_box_product_name.text
    distributorprice = self.text_box_distributor_price.text
    retailprice = self.
    anvil.server.call('addProducts', product, distributorprice, retailprice)

