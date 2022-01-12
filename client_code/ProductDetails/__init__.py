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
    self.repeating_panel_1.items = app_tables.tbl_productdetails.search(User=anvil.users.get_user())
    self.refresh()
    
  def refresh(self, **event_args):
    self.set_event_handler("x-refresh", self.refresh)
    
  def button_close_click(self, **event_args):
   open_form('Main')

  def button_save_click(self, **event_args):
    product = self.text_box_product_name.text
    distributorprice = self.text_box_distributor_price.text
    retailprice = self.text_box_retail_price.text
    
    if product == '' or product.isspace():
      alert("Please enter product name to continue")
    elif distributorprice is None:
      alert("Please enter distributor price to continue")
    elif retailprice is None:
      alert("Please enter retail price to continue")
    elif product.lower() == anvil.server.call_s('checkduplicateproduct', product.lower()):
        alert(f'{self.text_box_product_name.text} exists in the system. Please add another product.')
        self.text_box_product_name.text = None
    elif product and distributorprice and retailprice:
      anvil.server.call('addProducts', product.lower(), distributorprice, retailprice)
      alert('Product Details Added Successfully')
      self.text_box_product_name.text = None
      self.text_box_distributor_price.text = None
      self.text_box_retail_price.text = None
      
      self.repeating_panel_1.items = app_tables.tbl_productdetails.search(User=anvil.users.get_user())
      
    