# Image to PDF Converter

**Image to PDF Converter** is a lightweight desktop application designed to simplify image-to-PDF conversion and PDF merging tasks. It provides an intuitive graphical interface powered by Tkinter, allowing users to easily organize and convert images into professional PDF documents, as well as combine multiple PDF files into a single consolidated document with custom ordering.

## Features

- **Image to PDF Conversion**: Convert single or multiple images (JPG, JPEG, PNG, BMP) to PDF format
- **Image Ordering**: Easily arrange images in the desired order before conversion
- **Image Preview**: View thumbnail previews of all selected images
- **PDF Merging**: Combine multiple PDF files into a single document
- **Reorderable PDFs**: Arrange PDF files in the desired order before merging
- **Intuitive GUI**: User-friendly graphical interface built with Tkinter

## Requirements

- Python 3.6+
- tkinter
- Pillow (PIL)
- PyPDF2
- img2pdf

## Installation

1. Clone the repository:
```bash
git clone https://github.com/barisertugrul/image-to-pdf.git
cd image-to-pdf
```

2. Install required dependencies:
```bash
pip install Pillow PyPDF2 img2pdf
```

Note: `tkinter` is usually included with Python. If not, install it using your package manager.

## Usage

1. Run the application:
```bash
python image_to_pdf.py
```

2. **Converting Images to PDF**:
   - Click "Add Image" to select one or more image files
   - Use the arrow buttons to reorder images
   - Preview your images in the preview section
   - Click "Convert to PDF" and choose the save location
   - Your PDF will be created with images in the selected order

3. **Merging PDFs**:
   - Click "Add PDF" to select one or more PDF files
   - Use the arrow buttons to reorder PDFs
   - Click "Merge PDFs" and choose the save location
   - Your merged PDF will be created with files in the selected order

## Controls

### Image Conversion Panel
- **Add Image**: Select images to convert
- **Remove Selected**: Delete selected image(s) from the list
- **↑/↓**: Move selected image(s) up or down in the order
- **Convert to PDF**: Convert selected images to PDF

### PDF Merging Panel
- **Add PDF**: Select PDF files to merge
- **Remove Selected**: Delete selected PDF(s) from the list
- **↑/↓**: Move selected PDF(s) up or down in the order
- **Merge PDFs**: Merge selected PDFs into one file

## Supported Image Formats

- JPG / JPEG
- PNG
- BMP

## License

This project is open source and available for educational and personal use.

## Author

Barış Ertuğrul

## Contributing

Feel free to fork this project and submit pull requests for any improvements or bug fixes.
