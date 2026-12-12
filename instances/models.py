from django.db import models


class Department(models.Model):
    name = models.CharField(max_length=64, unique=True, verbose_name="部门名称")
    code = models.CharField(max_length=32, unique=True, blank=True, null=True, verbose_name="部门编码")
    remark = models.TextField(blank=True, default="", verbose_name="备注")

    class Meta:
        db_table = "ops_department"
        ordering = ["id"]
        verbose_name = "部门"
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.name


class Cluster(models.Model):
    name = models.CharField(max_length=64, verbose_name="集群名称")
    department = models.ForeignKey(
        Department,
        on_delete=models.PROTECT,
        related_name="clusters",
        verbose_name="所属部门",
    )
    region = models.CharField(max_length=32, blank=True, default="", verbose_name="所在区域")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")

    class Meta:
        db_table = "ops_cluster"
        ordering = ["id"]
        verbose_name = "集群"
        verbose_name_plural = verbose_name
        unique_together = ("department", "name")

    def __str__(self):
        return self.name


class DatabaseInstance(models.Model):
    ENGINE_CHOICES = (
        ("mysql", "MySQL"),
        ("postgresql", "PostgreSQL"),
        ("redis", "Redis"),
        ("mongodb", "MongoDB"),
    )
    STATUS_CHOICES = (
        (0, "已停用"),
        (1, "运行中"),
    )

    name = models.CharField(max_length=64, unique=True, verbose_name="实例名称")
    cluster = models.ForeignKey(
        Cluster,
        on_delete=models.PROTECT,
        related_name="instances",
        verbose_name="所属集群",
    )
    engine = models.CharField(
        max_length=16, choices=ENGINE_CHOICES, default="mysql", verbose_name="数据库类型"
    )
    host = models.CharField(max_length=128, verbose_name="主机地址")
    port = models.PositiveSmallIntegerField(verbose_name="端口")
    username = models.CharField(max_length=64, verbose_name="账号")
    password = models.CharField(max_length=512, blank=True, default="", verbose_name="密码密文")
    status = models.SmallIntegerField(choices=STATUS_CHOICES, default=1, verbose_name="状态")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新时间")

    class Meta:
        db_table = "ops_database_instance"
        ordering = ["id"]
        verbose_name = "数据库实例"
        verbose_name_plural = verbose_name
        unique_together = ("host", "port")

    def __str__(self):
        return self.name
