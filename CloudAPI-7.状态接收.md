← [上一页: 6.发现协议](CloudAPI-6.发现协议) | [下一页: 7.2.URI](CloudAPI-7.2.URI)

---

# 7.状态接收

第三方应用可以关注设备状态的更改事件。LifeSmart OpenAPl 服务提供以 WebSocket 方式接入，关注设备的状态更改事件。

**Note:**

- 第一次认证成功后，Socket将保持连接，可以对该连接发送wbAuth和RmAuth接口请求。
- wbAuth：WebSocket认证，一次认证一个用户，可以在一个连接多次认证，达到单连接多用户的效果，并且可以持续认证；
- RmAuth：WebSocket认证移除，一次移除一个用户，用户数到零时，连接自动断开；


---

← [上一页: 6.发现协议](CloudAPI-6.发现协议) | [下一页: 7.2.URI](CloudAPI-7.2.URI)

[📋 返回目录](Home)