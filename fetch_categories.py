import json

def get_categories():
    """
    返回 bioRxiv 和 medRxiv 的完整学科分类列表。
    这些列表基于官方文档和成熟的 R 语言包 medrxivr 的参考。
    """
    categories = {
        "biorxiv": [
            "Animal Behavior and Cognition",
            "Biochemistry",
            "Bioengineering",
            "Bioinformatics",
            "Biophysics",
            "Cancer Biology",
            "Cell Biology",
            "Developmental Biology",
            "Ecology",
            "Evolutionary Biology",
            "Genetics",
            "Genomics",
            "Immunology",
            "Microbiology",
            "Molecular Biology",
            "Neuroscience",
            "Paleontology",
            "Pathology",
            "Pharmacology and Toxicology",
            "Physiology",
            "Plant Biology",
            "Scientific Communication and Education",
            "Synthetic Biology",
            "Systems Biology",
            "Zoology"
        ],
        "medrxiv": [
            "Addiction Medicine",
            "Allergy and Immunology",
            "Anesthesia",
            "Cardiovascular Medicine",
            "Dentistry and Oral Medicine",
            "Dermatology",
            "Emergency Medicine",
            "Endocrinology",
            "Epidemiology",
            "Forensic Medicine",
            "Gastroenterology",
            "Genetic and Genomic Medicine",
            "Geriatric Medicine",
            "Health Economics",
            "Health Informatics",
            "Health Policy",
            "Health Systems and Quality Improvement",
            "Hematology",
            "HIV/AIDS",
            "Infectious Diseases",
            "Intensive Care and Critical Care Medicine",
            "Medical Education",
            "Medical Ethics",
            "Nephrology",
            "Neurology",
            "Nursing",
            "Nutrition",
            "Obstetrics and Gynecology",
            "Occupational and Environmental Health",
            "Oncology",
            "Ophthalmology",
            "Orthopedics",
            "Otolaryngology",
            "Pain Medicine",
            "Palliative Medicine",
            "Pathology",
            "Pediatrics",
            "Pharmacology and Therapeutics",
            "Physical Medicine and Rehabilitation",
            "Physiology",
            "Primary Care Research",
            "Psychiatry",
            "Public and Global Health",
            "Radiology and Imaging",
            "Respiratory Medicine",
            "Rheumatology",
            "Sexual and Reproductive Health",
            "Sports Medicine",
            "Surgery",
            "Toxicology",
            "Transplantation",
            "Urology"
        ]
    }
    return categories

def save_to_json(data, filename="categories.json"):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    print(f"成功保存分类数据到 {filename}")

if __name__ == "__main__":
    data = get_categories()
    save_to_json(data)
