import os, socket, threading
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from PIL import Image
import customtkinter as ctk
from tkinter import messagebox
from dotenv import load_dotenv

# Load .env
load_dotenv()

# Secure key loading
key = os.getenv("SHARED_KEY")
if key is None:
    raise ValueError("SHARED_KEY not found in .env")

SHARED_KEY = bytes.fromhex(key)

PORT = 5000
