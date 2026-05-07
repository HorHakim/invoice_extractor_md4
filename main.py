import pandas
from invoice_extractor import InvoiceExtractor
from tqdm import tqdm
import os
import shutil
from datetime import datetime

from matching import InvoiceMatching

def extract_all_invoices(dataset_path):
	if os.path.exists("./invoices_extraction.csv"):
		extracted_invoices_df = pandas.read_csv("./invoices_extraction.csv")

		number_of_extracted_invoices = len(extracted_invoices_df)

		if number_of_extracted_invoices == len(os.listdir(dataset_path)):
			print("Le fichier existe déjà pas besoin de le recalculer")
			return extracted_invoices_df

		else:
			print("Le fichier existe déjà mais ne contient pas le bon nombre d'éléments..")
			if not os.path.exists("./archive"):
				os.makedirs("./archive")

			shutil.move(
				"invoices_extraction.csv", 
				os.path.join("./archive", f"invoices_extraction{datetime.now().strftime("%Y-%m-%d")}.csv")
			)

	print("Extaction d'information des factures")
	invoice_extractor_object = InvoiceExtractor()

	dates, vendors, amounts, currencies, invoices_names = [], [], [], [], []
	for receipts_name in tqdm(os.listdir(dataset_path), total=len(os.listdir(dataset_path))):
		receipts_path = os.path.join(dataset_path, receipts_name)

		invoice_extraction = invoice_extractor_object.extract_info_from_receipt(receipts_path)
		dates.append(invoice_extraction["date"])
		vendors.append(invoice_extraction["vendor"]) 
		amounts.append(invoice_extraction["amount"])
		currencies.append(invoice_extraction["currency"]) 
		invoices_names.append(receipts_name)

	extracted_invoices_df = pandas.DataFrame.from_dict(
		{
			"dates": dates,
			"vendors": vendors,
			"amounts": amounts,
			"currencies": currencies,
			"invoices_names": invoices_names,
		}
	)
	extracted_invoices_df.to_csv("invoices_extraction.csv", index=False)
	return extracted_invoices_df




if __name__ == "__main__":
	dataset_path="./dataset/receipts"
	bank_statement_path = "./dataset/bank_statements/releve_01.csv"
	extracted_invoices_df = extract_all_invoices(dataset_path)
	InvoiceMatching(bank_statement_path, extracted_invoices_df)