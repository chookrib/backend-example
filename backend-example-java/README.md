# backend-example-java

## 准备工作
- 复制 application.yaml 为 application-local.yaml

## 编译项目
```shell
.\mvnw.cmd clean package
```

## 运行项目
```shell
.\mvnw.cmd spring-boot:run "-Dspring-boot.run.profiles=local"
```
或者
```shell
java -jar target\backend-example-java-RELEASE-[时间戳].jar --spring.profiles.active=local
```

