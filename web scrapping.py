import tkinter as tk
from tkinter import ttk, scrolledtext, filedialog, messagebox
import requests
from bs4 import BeautifulSoup

def scrape_data():
    url = url_entry.get()
    target = target_entry.get()
    output_text.delete(1.0, tk.END)  # Clear previous output
    status_label.config(text="Scraping...")
    scrape_button.config(state="disabled")  # Disable button during scraping

    try:
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
        response = requests.get(url, headers=headers)
        response.raise_for_status()  # Raise an exception for bad status codes
        soup = BeautifulSoup(response.content, 'html.parser')

        if target:
            elements = soup.select(target)  # Use CSS selector
            scraped_texts = [element.get_text(strip=True) for element in elements]
        else:
            # Basic example: get all paragraph texts if no target specified
            paragraphs = soup.find_all('p')
            scraped_texts = [p.get_text(strip=True) for p in paragraphs]

        if scraped_texts:
            output_text.insert(tk.END, "\n".join(scraped_texts))
            status_label.config(text="Scraping Done!")
        else:
            output_text.insert(tk.END, "No data found matching the criteria.")
            status_label.config(text="No data found.")

    except requests.exceptions.RequestException as e:
        output_text.insert(tk.END, f"Error fetching URL: {e}")
        status_label.config(text="Error!")
    except Exception as e:
        output_text.insert(tk.END, f"An error occurred: {e}")
        status_label.config(text="Error!")
    finally:
        scrape_button.config(state="normal")  # Re-enable button

def save_output():
    content = output_text.get(1.0, tk.END).strip()
    if not content:
        messagebox.showwarning("No Content", "There is no content to save.")
        return
    file_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
    if file_path:
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            messagebox.showinfo("Saved", f"Content saved to {file_path}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save file: {e}")

def clear_output():
    output_text.delete(1.0, tk.END)
    status_label.config(text="")

# --- UI Setup ---
window = tk.Tk()
window.title("Enhanced Web Scraper")
window.geometry("700x500")  # Set initial size

# URL Input
url_label = ttk.Label(window, text="Enter URL:")
url_label.grid(row=0, column=0, padx=5, pady=5, sticky="w")
url_entry = ttk.Entry(window, width=50)
url_entry.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

# Target Selector (Optional)
target_label = ttk.Label(window, text="CSS Selector (Optional):")
target_label.grid(row=1, column=0, padx=5, pady=5, sticky="w")
target_entry = ttk.Entry(window, width=50)
target_entry.grid(row=1, column=1, padx=5, pady=5, sticky="ew")

# Buttons Frame
buttons_frame = ttk.Frame(window)
buttons_frame.grid(row=2, column=0, columnspan=2, pady=10)

scrape_button = ttk.Button(buttons_frame, text="Scrape", command=scrape_data)
scrape_button.pack(side=tk.LEFT, padx=5)

clear_button = ttk.Button(buttons_frame, text="Clear Output", command=clear_output)
clear_button.pack(side=tk.LEFT, padx=5)

save_button = ttk.Button(buttons_frame, text="Save Output", command=save_output)
save_button.pack(side=tk.LEFT, padx=5)

# Output Text Area
output_text = scrolledtext.ScrolledText(window, width=60, height=15, wrap=tk.WORD)
output_text.grid(row=3, column=0, columnspan=2, padx=5, pady=5, sticky="nsew")

# Status Label
status_label = ttk.Label(window, text="")
status_label.grid(row=4, column=0, columnspan=2, pady=5)

# Configure grid weights for resizing
window.grid_columnconfigure(1, weight=1)
window.grid_rowconfigure(3, weight=1)

window.mainloop()