import pandas
from invoice_extractor import InvoiceExtractor
from tqdm import tqdm
import os

def extract_all_invoices(dataset_path):
	invoice_extractor_object = InvoiceExtractor()

	dates, vendors, amounts, currencies = [], [], [], [] 
	for receipts_name in tqdm(os.listdir(dataset_path), total=len(os.listdir(dataset_path))):
		receipts_path = os.path.join(dataset_path, receipts_name)

		invoice_extraction = invoice_extractor_object.extract_info_from_receipt(receipts_path)
		dates.append(invoice_extraction["date"])
		vendors.append(invoice_extraction["vendor"]) 
		amounts.append(invoice_extraction["amount"])
		currencies.append(invoice_extraction["currency"]) 

	pandas.DataFrame.from_dict(
		{
			"dates": dates,
			"vendors": vendors,
			"amounts": amounts,
			"currencies": currencies,
		}
	).to_csv("invoices_extraction.csv", index=False)


if __name__ == "__main__":
	dataset_path="./dataset/receipts"
	extract_all_invoices(dataset_path)