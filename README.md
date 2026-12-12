# Flow — 会记住你的待办

一个 tkinter 写的待办应用：注册登录（密码加盐哈希）、日历视图、即时 / 长期 / 无时限三类事项、统计、系统托盘常驻。
原版是 2026 年写的单文件（`TaskFlow.pyw`，3937 行），这里把规则、界面、存储分层，并补了 8 个用例。

## 玩法

- 首次启动注册账号；勾「记住我」下次自动登录
- 左侧日历选日期，右侧增删事项；三类事项：即时（带时间点）、长期（起止）、无时限
- 完成的事情归档，顶部有完成率统计
- 关闭窗口默认收进托盘，托盘菜单里退出

## 运行

```bash
pip install -r requirements.txt
python main.py          # 或 python -m flow
```

依赖：`tkinter`（自带）+ `pystray` + `Pillow`（托盘图标）。

## 结构

```
flow/
  store.py    UserManager：注册 / 登录 / 记住我，users.json + app_config.json
  models.py   TodoItem：一条待办，to_dict / from_dict / get_time_info
  widgets.py  自绘按钮
  login.py    登录 / 注册窗口
  ui.py       主窗口：日历、清单、统计、托盘
  app.py      启动画面与入口
tests/test_core.py  8 个用例：序列化往返、密码被哈希、重复注册被拒、错误密码被拒
```

## 测试

```bash
python -m unittest discover -s tests
```

## 打包

```bash
pip install pyinstaller
pyinstaller --noconfirm --onefile --windowed --icon icon.ico main.py
```

## 与原版的差别

- 单文件 3937 行拆成 6 个模块；**玩法未改**
- 用户数据与配置仍在**当前工作目录**（`users.json` / `app_config.json`）—— 这是原版行为，没动；
  要搬到 `%APPDATA%` 的话改 `UserManager.__init__` 里的两个文件名即可
- `main()` 改成 `run()`，`QApplication` 之类的副作用只在 `run()` 里发生（tkinter 这边是 `Tk()`）
- 密码仍是「哈希后存盘」而不是明文（原版就是这样，测试里锁住了这一点）

## 已知问题

- `UserManager` 把 `users.json` 写在启动目录，从只读目录启动会静默失败
- 记住我的密码是 base64 编码（不是加密），只做「下次自动填」用

## License

MIT
