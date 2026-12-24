package com.example.backend;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.boot.system.ApplicationHome;
import org.springframework.stereotype.Component;

import java.io.InputStream;
import java.util.Properties;

/**
 * 应用信息，只依赖类加载器与自身的类定位，与启动方式无关
 */
@Component
public class ApplicationMetadata {

    private static final Logger logger = LoggerFactory.getLogger(ApplicationMetadata.class);

    private final ApplicationHome applicationHome;

    public ApplicationMetadata() {
        // 用本应用自己的类定位 JAR/类目录，不依赖任何静态状态
        this.applicationHome = new ApplicationHome(ApplicationMetadata.class);
    }

    /**
     * 取应用文件名
     */
    public String getFileName() {
        return applicationHome.getSource().getName();
    }

    /**
     * 从 MANIFEST.MF 取信息
     */
    public Properties getManifestProperties() {
        Properties props = new Properties();
        try (InputStream inputStream = ApplicationMetadata.class.getClassLoader()
                .getResourceAsStream("META-INF/MANIFEST.MF")) {

            if (inputStream == null) {
                logger.warn("读取 META-INF/MANIFEST.MF 失败: 文件不存在");
                return props;
            }

            props.load(inputStream);
            return props;
        } catch (Exception ex) {
            logger.warn("读取 META-INF/MANIFEST.MF 失败: {}", ex.getMessage());
        }

        return props;
    }
}