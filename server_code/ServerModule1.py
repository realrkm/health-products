import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server
from datetime import datetime, timedelta
import anvil.tz


@anvil.server.callable
def addProducts(product, distributorprice,retailprice):
  app_tables.tbl_productdetails.add_row(Product=product, DistributorPrice=distributorprice, RetailPrice=retailprice, User=anvil.users.get_user(), DateCreated=(datetime.now(anvil.tz.tzlocal()) + timedelta(hours = 3)).strftime("%d-%m-%Y %H:%M:%S") + ' EAT')
  
@anvil.server.callable
def checkduplicateproduct(product):
  for row in app_tables.tbl_productdetails.search():
    if row['Product'] == product:
      return product

@anvil.server.callable
def UpdateProducts(oldproduct, olddistributorprice, oldretailprice, product, distributorprice,retailprice):
  updaterow = app_tables.tbl_productdetails.search(Product=oldproduct,DistributorPrice=olddistributorprice,RetailPrice=oldretailprice,User=anvil.users.get_user())
  updaterow.update(Product=product, DistributorPrice=distributorprice, RetailPrice=retailprice, User=anvil.users.get_user(), DateCreated=(datetime.now(anvil.tz.tzlocal()) + timedelta(hours = 3)).strftime("%d-%m-%Y %H:%M:%S") + ' EAT')