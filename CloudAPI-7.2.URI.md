← [上一页: 7.状态接收](CloudAPI-7.状态接收) | [下一页: 7.3.Websocket认证](CloudAPI-7.3.Websocket认证)

---

# 7.2.URI

根据不同的用户账号（LifeSmart用户）所在的服务区域，WebSocket服务需要使用对应的服务地址。svrrgnid 为服务分区标记，在户授权成功后将会返回对应的
svrrgnid信息。根据不同的 svrrgnid 使用以下对应的 WebSocket URL:

| Service Type       | svrrgnid | URL                                        |
|:-------------------|:---------|:-------------------------------------------|
| Websocket with SSL | GS       | `wss://api.ilifesmart.com:8443/wsapp/`     |
| Websocket with SSL | CN0      | `wss://api.cn0.ilifesmart.com:8443/wsapp/` |
| Websocket with SSL | VIP1     | `wss://api.cn1.ilifesmart.com:8443/wsapp/` |
| Websocket with SSL | CN2      | `wss://api.cn2.ilifesmart.com:8443/wsapp/` |
| Websocket with SSL | AME      | `wss://api.us.ilifesmart.com:8443/wsapp/`  |
| Websocket with SSL | EUROPE   | `wss://api.eur.ilifesmart.com/wsapp/`      |
| Websocket with SSL | JAP      | `wss://api.jp.ilifesmart.com:8443/wsapp/`  |
| Websocket with SSL | APZ      | `wss://api.apz.ilifesmart.com:8443/wsapp/` |

**注意：**

webSocketURL地址的选择，必须根据用户授权成功后返回的 svrrgnid 保持一致，否则不会正常工作，websocket不支持跨区使用。


---

← [上一页: 7.状态接收](CloudAPI-7.状态接收) | [下一页: 7.3.Websocket认证](CloudAPI-7.3.Websocket认证)

[📋 返回目录](Home)