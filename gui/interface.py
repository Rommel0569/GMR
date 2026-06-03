import tkinter as tk
from tkinter import messagebox

from crypto.keygen import KeyGenerator
from crypto.signer import Signer
from crypto.verifier import Verifier


class GMRInterface:

    def __init__(self):

        self.window = tk.Tk()

        self.window.title(
            "Goldwasser-Micali-Rivest"
        )

        self.window.geometry("1100x750")

        self.window.configure(
            bg="#f5f7fa"
        )

        self.public_key = None
        self.private_key = None

        self.signature = None

        self.signer = None

        self.verifier = Verifier()

        self.build_ui()

    def build_ui(self):

        title = tk.Label(

            self.window,

            text="Goldwasser-Micali-Rivest Signature Scheme",

            font=("Segoe UI", 20, "bold"),

            bg="#f5f7fa"
        )

        title.pack(pady=20)

        self.message_entry = tk.Entry(

            self.window,

            width=60,

            font=("Segoe UI", 12)
        )

        self.message_entry.pack(
            pady=10
        )

        buttons = tk.Frame(
            self.window,
            bg="#f5f7fa"
        )

        buttons.pack()

        tk.Button(

            buttons,

            text="Generar Claves",

            width=18,

            command=self.generate_keys

        ).grid(row=0, column=0, padx=5)

        tk.Button(

            buttons,

            text="Firmar",

            width=18,

            command=self.sign_message

        ).grid(row=0, column=1, padx=5)

        tk.Button(

            buttons,

            text="Verificar",

            width=18,

            command=self.verify_signature

        ).grid(row=0, column=2, padx=5)

        tk.Button(

            buttons,

            text="Modificar Mensaje",

            width=18,

            command=self.attack_message

        ).grid(row=0, column=3, padx=5)

        self.output = tk.Text(

            self.window,

            width=120,

            height=30,

            font=("Consolas", 10)
        )

        self.output.pack(
            pady=20
        )

    def generate_keys(self):

        kg = KeyGenerator()

        (
            self.public_key,
            self.private_key
        ) = kg.generate_keys()

        self.signer = Signer(
            self.public_key
        )

        self.output.delete(
            "1.0",
            tk.END
        )

        self.output.insert(

            tk.END,

            "=========== GMR KEYS ===========\n\n"
        )

        self.output.insert(

            tk.END,

            f"N = {self.public_key['N']}\n"
        )

        self.output.insert(

            tk.END,

            f"p = {self.private_key['p']}\n"
        )

        self.output.insert(

            tk.END,

            f"q = {self.private_key['q']}\n\n"
        )

        self.output.insert(

            tk.END,

            "=========== REF TREE ===========\n\n"
        )

        self.output.insert(

            tk.END,

            self.signer.tree.tree_string()
        )

    def sign_message(self):

        if not self.signer:

            messagebox.showerror(
                "Error",
                "Primero genere las claves"
            )

            return

        msg = self.message_entry.get()

        if not msg:

            messagebox.showerror(
                "Error",
                "Ingrese un mensaje"
            )

            return

        self.signature = self.signer.sign(
            msg
        )

        self.output.insert(

            tk.END,

            "\n\n=========== SIGNATURE ===========\n\n"
        )

        self.output.insert(

            tk.END,

            f"Message : {msg}\n\n"
        )

        self.output.insert(

            tk.END,

            "SHA-256 HASH\n\n"
        )

        self.output.insert(

            tk.END,

            f"{self.signature['hash']}\n\n"
        )

        self.output.insert(

            tk.END,

            "Path :\n"
        )

        self.output.insert(

            tk.END,

            " -> ".join(
                self.signature["path"]
            )
        )

        self.output.insert(

            tk.END,

            "\n\nTags:\n"
        )

        for tag in self.signature["tags"]:

            self.output.insert(

                tk.END,

                f"{tag}\n"
            )

    def verify_signature(self):

        if not self.signature:

            return

        result = self.verifier.verify(
            self.signature
        )

        self.output.insert(

            tk.END,

            "\n\n=========== VERIFY ===========\n\n"
        )

        if result:

            self.output.insert(

                tk.END,

                "✓ VALID SIGNATURE\n"
            )

        else:

            self.output.insert(

                tk.END,

                "✗ INVALID SIGNATURE\n"
            )

    def attack_message(self):

        if not self.signature:

            return

        original = self.signature["message"]

        self.signature["message"] += "_MOD"

        self.output.insert(

            tk.END,

            "\n\n=========== ATTACK ===========\n\n"
        )

        self.output.insert(

            tk.END,

            f"Original : {original}\n"
        )

        self.output.insert(

            tk.END,

            f"Modified : {self.signature['message']}\n"
        )

        self.output.insert(

            tk.END,

            "Hash almacenado permanece igual.\n"
        )

    def run(self):

        self.window.mainloop()