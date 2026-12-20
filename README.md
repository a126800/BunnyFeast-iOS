# BunnyFeast iOS

Godot 导出的 iOS Xcode 工程。大体积资源按小于 GitHub 单文件限制的分片保存，Actions 会先还原原文件，再用 macOS runner 构建未签名 IPA。

## 构建未签名 IPA

进入 **Actions → Unsigned iOS IPA → Run workflow**。工作流会关闭 Xcode 代码签名，把 `.app` 放入标准 `Payload/` 目录并打包。此流程不读取 Apple 证书、描述文件或仓库 Secrets。

构建成功后，从 workflow run 的 **Artifacts** 下载 `BunnyFeast-Unsigned-IPA`。工作流保留 14 天。此 IPA 是未签名包，供 TrollStore 等支持未签名安装的环境导入；它不是可直接通过常规 iOS 安装流程安装的签名包。

## 本地工程

使用 Xcode 打开 `BunnyFeast_iOS.xcodeproj`。Bundle ID 当前为 `com.bunnyfeast.game`。
