from ._anvil_designer import RowTemplate2Template
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import datetime

class RowTemplate2(RowTemplate2Template):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    self.lblDate.text = self.item['Date']
    self.date_picker_1.date = self.item['Date']
    
    self.lblProduct.text = self.item['Product']['Product']
    self.drop_down_product.items = [(row['Product'], row) for row in anvil.server.call_s('selectpurchasedproducts')]
    
    self.lblQuantity.text = self.item['Quantity']
    self.text_box_quantity.text = self.item['Quantity']
    
    self.lblTotal.text = self.item['Total']
    self.lblTotal2.text = self.item['Total']
    
  def btnEdit_click(self, **event_args):
    self.btnEdit.visible = False
    self.data_row_panel_saveDetails.visible = True
  
  def drop_down_product_change(self, **event_args):
    row =  self.drop_down_product.selected_value
    
    if self.drop_down_product.selected_value and self.text_box_quantity.text:
      self.lblTotal2.text = row['DistributorPrice'] * self.text_box_quantity.text
    else:
      self.lblTotal2.text = None
      
  def text_box_quantity_change(self, **event_args):
    row =  self.drop_down_product.selected_value
    if self.drop_down_product.selected_value and self.text_box_quantity.text:
      self.lblTotal2.text = row['DistributorPrice'] * self.text_box_quantity.text
    else:
      self.lblTotal2.text = None
      
      
  def btnSave_click(self, **event_args):
    purchasedate = self.date_picker_1.date
    product = self.drop_down_product.selected_value
    quantity = self.text_box_quantity.text
    total = int(self.lblTotal2.text)
    
    if purchasedate is None:
      alert("Please enter edit purchase date to continue")
    elif purchasedate > datetime.date.today():
      alert("Sorry, future date not allowed")
    elif product is None:
      alert("Please select edit purchased product to continue")
    elif quantity is None:
      alert("Please enter edit purchased quantity")
    elif purchasedate and product and quantity:
      anvil.server.call_s('updatePurchase', self.item, purchasedate, product,quantity, total)
      alert("Purchase updated successfully")
      
      #Reopen form to sort and refresh purchase items
      open_form('PurchaseProduct')

  

