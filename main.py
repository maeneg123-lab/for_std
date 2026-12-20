from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi import Form
from sqldef import login, add_std, get_std, get_typ, add_block_def_def, get_blocks_def_def, auto_login, get_id, get_project, get_koky, get_name
from sql_chat import add_chat, get_chat, send_mes, test_chat, get_chats
from sql_kor import add_block_kor, add_kor, get_kor
from str_coc import test_std
import hashlib
from typing import List
import json
import uuid

app = FastAPI()

# Подключаем статику и шаблоны
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/leave_acc", response_class=HTMLResponse)
async def read_root(request: Request):
    if test_std(request.cookies.get("test_for_std")) == True:
        redirect = RedirectResponse(url="/", status_code=303)
        redirect.set_cookie(
            key="test_for_std",
            value="",  # Обязательно строка!
            max_age=60 * 60 * 24 * 365 * 10,
            httponly=True
        )
        return redirect

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    if test_std(request.cookies.get("test_for_std")) == True:
        res = get_std()
        return templates.TemplateResponse(request=request, name="index.html",
                                          context={"result": "success", "std": res})
    else:
        return templates.TemplateResponse(request=request, name="index.html", context={"result":"default", "std" : get_std()})

@app.get("/chats_list", response_class=HTMLResponse)
async def read_root(request: Request):
    if test_std(request.cookies.get("test_for_std")) == True:
        res = get_chats(request.cookies.get("test_for_std"))
        return templates.TemplateResponse(request=request, name="chats.html",context={"chats": res})
    else:
        return templates.TemplateResponse(request=request, name="index.html", context={"result":"default", "std" : get_std()})

@app.get("/isb", response_class=HTMLResponse)
async def read_root(request: Request):
    if test_std(request.cookies.get("test_for_std")) == True:
        res = get_kor(request.cookies.get("test_for_std"))
        new_kor = json.loads(res[0])
        result = get_id(new_kor)
        return templates.TemplateResponse(request=request, name="isb.html",
                                          context={"std": result})
    else:
        return templates.TemplateResponse(request=request, name="index.html", context={"result":"default", "std" : get_std()})

@app.get("/log", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse(request=request, name="log.html", context={"res": ""})

@app.get("/wriitenchat/{koky}", response_class=HTMLResponse)
async def read_root(request: Request, koky: str):
    print("1")
    result_test = test_chat([request.cookies.get("test_for_std"), koky])
    if result_test == False:
        print("2")
        res = add_chat([request.cookies.get("test_for_std"), koky], get_name(koky))
        name = get_name(koky)
        if res == True:
            return templates.TemplateResponse(request=request, name="chat.html", context={"chatId" : res, "name" : name})
    else:
        print("3")
        name = get_name(koky)
        return templates.TemplateResponse(request=request, name="chat.html", context={"chatId": result_test, "name": name})

@app.get("/chat/get_chat/{chat_id}")
async def read_root(request: Request, chat_id: int):
    result = []
    res = get_chat(chat_id)
    for i in res:
        for a, b in i.items():
            result.append({"user" : get_name(a), "text" : b})
    return JSONResponse(result)

@app.post("/chat/send", response_class=HTMLResponse)
async def read_root(request: Request, chat_id: int = Form(...), # Передайте chat_id через скрытое поле в форме
    text: str = Form(...)):
    if send_mes(chat_id, text, request.cookies.get("test_for_std")) == True:
        return JSONResponse({"status": "ok"})

@app.get("/add_block", response_class=HTMLResponse)
async def read_root(request: Request):
    if request.cookies.get("test_for_std"):
        return templates.TemplateResponse(request=request, name="add_block_for_port.html")

@app.get("/lk", response_class=HTMLResponse)
async def read_root(request: Request):
    res = get_typ(request.cookies.get("test_for_std"))
    return templates.TemplateResponse(request=request, name="lkindex.html", context={"typ": res[0]})

@app.get("/project/{id}", response_class=HTMLResponse)
async def read_root(request: Request, id : int):
    res = get_project(id)
    print(res['func'])
    if res != False:
        return templates.TemplateResponse(request=request, name="project_std.html", context={"res" : res})

@app.get("/block_std/{id}", response_class=HTMLResponse)
async def read_root(request: Request, id : int):
    res, url, name, wordek, kok = get_blocks_def_def(id)
    print(res)
    if res != False:
        if res == None:
            res = "у этого пользователя нету проектов в портфолио"
        return templates.TemplateResponse(request=request, name="block_std.html", context={"res" : res, "url" : url, "name" : name, "worker" : wordek, "kok":kok})

@app.get("/add_kor_std/{id}", response_class=HTMLResponse)
async def read_root(request: Request, id : int):
    if add_block_kor(request.cookies.get("test_for_std"), id) != False:
        return RedirectResponse(url="/", status_code=303)

@app.post("/add_block_def", response_class=HTMLResponse)
async def read_root(request: Request, block_name: str = Form(...), block_opt: str = Form(...), item: List[str] = Form(...), val: List[str] = Form(...)):
    result = {}
    for i in range(0, len(item)):
        result[item[i]] = val[i]
    func_str = json.dumps(result, ensure_ascii=False)
    if add_block_def_def(block_name,block_opt, request.cookies.get("test_for_std"), func_str) == True:
        return templates.TemplateResponse(request=request, name="add_block_for_port.html", context={"res": "успешное добавление"})
    else:
        return templates.TemplateResponse(request=request, name="add_block_for_port.html", context={"res": "ошибка добавления"})

@app.post("/logindef", response_class=HTMLResponse)
async def read_root(request: Request, name: str = Form(...), password: str = Form(...)):
    password = hashlib.sha256(password.encode())  # Не забываем про кодировку
    hex_dig = password.hexdigest()
    res = login(name, hex_dig)
    if res != False:
        redirect = RedirectResponse(url="/", status_code=303)
        redirect.set_cookie(
            key="test_for_std",
            value=res[0],  # Обязательно строка!
            max_age=60 * 60 * 24 * 365 * 10,
            httponly=True
        )
        return redirect
    else:
        return templates.TemplateResponse(request=request, name="log.html", context={"res": "неверный пороль или имя"})

@app.get("/regis", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse(request=request, name="reg.html", context={"res": ""})

@app.post("/registerdef", response_class=HTMLResponse)
async def read_root(request: Request, name: str = Form(...), password: str = Form(...), amount: str = Form(...), url: str = Form(...), worker: str = Form(...)):
    password = hashlib.sha256(password.encode())  # Не забываем про кодировку
    hex_dig = password.hexdigest()
    res1 = add_std(name, hex_dig, amount, url, worker)
    if res1 == False:
        return
    print(res1)
    res = add_kor(res1)
    if res != False:
        redirect = RedirectResponse(url="/", status_code=303)
        redirect.set_cookie(
            key="test_for_std",
            value=res1,  # Обязательно строка!
            max_age=60 * 60 * 24 * 365 * 10,
            httponly=True
        )
        return redirect
    else:
        return templates.TemplateResponse(request=request, name="reg.html", context={"res": "такой пользователь уже есть"})