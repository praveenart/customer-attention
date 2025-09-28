from datasets import load_dataset   

dataset = load_dataset("ai-lab/MBD", data_files='client_split.tar.gz')

for i in range(100):
    if dataset["train"][i] == 'Positiv':
        print(dataset["train"][i])