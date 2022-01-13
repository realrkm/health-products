from ._anvil_designer import PurchaseProductTemplate
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class PurchaseProduct(PurchaseProductTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    self.drop_down_product.items = [(row['Product'], row) for row in anvil.server.call_s('selectpurchasedproducts')]
    self.repeating_panel_1.items = app_tables.tbl_productpurchase.search(tables.order_by("Date",ascending=False),tables.order_by("Product", ascending=True),User=anvil.users.get_user())
    #row2 = app_tables.tbl_productpurchase.search(tables.order_by("Date",ascending=False),tables.order_by("Product", ascending=True),User=anvil.users.get_user())
    #for x in row2:
    #  getDate = x['Date']
    #  getQuantity = x['Quantity']
     # getTotal = x['Total']
      
     # for v in x:
      #  if v[0] == "Product":
       #   for w in v[1]:
        #    if w[0] == "Product":
         #     getProduct = w[1]
      #self.repeating_panel_1.items = [getDate,getProduct,getQuantity,getTotal]
    
    self.refresh()
    
  def refresh(self, **event_args):
    self.set_event_handler("x-refresh", self.refresh)
  def drop_down_product_change(self, **event_args):
    row =  self.drop_down_product.selected_value
    if self.drop_down_product.selected_value and self.text_box_quantity_bought.text:
      self.text_box_total.text = row['DistributorPrice'] * self.text_box_quantity_bought.text
    else:
      self.text_box_total.text = None
      
  def text_box_quantity_bought_change(self, **event_args):
    row =  self.drop_down_product.selected_value
    if self.drop_down_product.selected_value and self.text_box_quantity_bought.text:
      self.text_box_total.text = row['DistributorPrice'] * self.text_box_quantity_bought.text
    else:
      self.text_box_total.text = None

  def button_save_click(self, **event_args):
    purchasedate = self.date_picker_purchase.date
    product = self.drop_down_product.selected_value
    quantity = self.text_box_quantity_bought.text
    total = self.text_box_total.text
    
    if purchasedate is None:
      alert("Please enter purchase date to continue")
    elif product is None:
      alert("Please select purchased product to continue")
    elif quantity is None:
      alert("Please enter purchased quantity")
    elif purchasedate and product and quantity:
      anvil.server.call_s('addPurchase', purchasedate, product,quantity, total)
      alert("Purchase Details Added Successfully")
      self.date_picker_purchase.date = None
      self.drop_down_product.selected_value = None
      self.text_box_quantity_bought.text = None
      self.text_box_total.text = None
      
      self.repeating_panel_1.items = anvil.server.call_s('fetchPurchase')
      
  def button_close_click(self, **event_args):
    open_form('Main')
      

  