//import
import express from "express";
//import bodyParser from "body-parser";
import { getDB, initDB } from "./db.js";



//initialises l'app
const app = express();
app.use(express.json());

initDB();
//nodemon c'est un petit package pour relancer automatiquement le serveur
const PORT = 3000;

app.post("/users",async(req,res) => {
    const body = req.body;
    const name = body.name;

    if(!name || typeof name !== "string"){
        res.statusCode = 400;
        res.json({error:"Invalid name"});
        return;
    }
    const db = getDB();
    await db.run(`
        INSERT INTO users (name)
        VALUES(?)`,
        [name]
        );
    
     const user = await db.get("SELECT * FROM users WHERE id = (SELECT last_insert_rowid())"
    );
    res.json(user);
});


app.get("/users",(req,res) =>{
    res.json([
        {id:1,
        },
        {
            id:2,
        },
    ]);
});

app.get("/about",(req,res) =>{
    res.send("<h1>Bonsoir</h1>");
});
app.listen(3000, () =>{
    console.log("My app is running on URL http://localhost:${PORT}");
});