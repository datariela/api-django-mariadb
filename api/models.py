# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class BasAlimento(models.Model):
    ali_id = models.AutoField(primary_key=True, db_comment='Id')
    ali_nombre = models.CharField(max_length=255, db_comment='Nombre')
    ali_fkcategoria = models.ForeignKey('BasCategoria', models.DO_NOTHING, db_column='ali_fkcategoria', db_comment='Categoria')
    ali_fktipoalimento = models.ForeignKey('BasTipoAlimento', models.DO_NOTHING, db_column='ali_fktipoAlimento', db_comment='TipoAlimento')  # Field name made lowercase.
    ali_fkunidadmedida = models.ForeignKey('BasUnidadMedida', models.DO_NOTHING, db_column='ali_fkunidadMedida', db_comment='UnidadMedida')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'bas_alimento'


class BasAlimentoCafeteria(models.Model):
    alicaf_fkalimento = models.ForeignKey(BasAlimento, models.DO_NOTHING, db_column='alicaf_fkalimento', db_comment='Alimento')
    alicaf_fkcafeteria = models.ForeignKey('BasCafeteria', models.DO_NOTHING, db_column='alicaf_fkcafeteria', db_comment='Cafeteria')
    alicaf_precio = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Precio')
    alicaf_disponible = models.IntegerField(db_comment='Disponible')

    class Meta:
        managed = False
        db_table = 'bas_alimento_cafeteria'


class BasCafeteria(models.Model):
    caf_id = models.AutoField(primary_key=True, db_comment='Id')
    caf_nombre = models.CharField(max_length=255, db_comment='Nombre')
    caf_ubicacion = models.CharField(max_length=255, db_comment='Ubicacion')
    caf_activo = models.IntegerField(db_comment='Activo')

    class Meta:
        managed = False
        db_table = 'bas_cafeteria'


class BasCategoria(models.Model):
    cat_id = models.AutoField(primary_key=True, db_comment='Id')
    cat_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'bas_categoria'


class BasDiaSemana(models.Model):
    diasem_id = models.AutoField(primary_key=True, db_comment='Id')
    diasem_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'bas_dia_semana'


class BasEstadoRecomendacion(models.Model):
    estrec_id = models.AutoField(primary_key=True, db_comment='Id')
    estrec_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'bas_estado_recomendacion'


class BasHorario(models.Model):
    hor_id = models.AutoField(primary_key=True, db_comment='Id')
    hor_nombre = models.CharField(max_length=255, db_comment='Nombre')
    hor_horainicio = models.DateTimeField(db_column='hor_horaInicio', db_comment='HoraInicio')  # Field name made lowercase.
    hor_horafin = models.DateTimeField(db_column='hor_horaFin', db_comment='HoraFin')  # Field name made lowercase.
    hor_fkturno = models.ForeignKey('BasTurno', models.DO_NOTHING, db_column='hor_fkturno', db_comment='Turno')
    hor_fkdiasemana = models.ForeignKey(BasDiaSemana, models.DO_NOTHING, db_column='hor_fkdiaSemana', db_comment='DiaSemana')  # Field name made lowercase.
    hor_fkcafeteria = models.ForeignKey(BasCafeteria, models.DO_NOTHING, db_column='hor_fkcafeteria', db_comment='Cafeteria')

    class Meta:
        managed = False
        db_table = 'bas_horario'


class BasMotivoDesperdicio(models.Model):
    motdes_id = models.AutoField(primary_key=True, db_comment='Id')
    motdes_nombre = models.CharField(max_length=255, db_comment='Nombre')
    motdes_descripcion = models.CharField(max_length=255, db_comment='Descripci�n')

    class Meta:
        managed = False
        db_table = 'bas_motivo_desperdicio'


class BasNivelDesperdicio(models.Model):
    nivdes_id = models.AutoField(primary_key=True, db_comment='Id')
    nivdes_nombre = models.CharField(max_length=255, db_comment='Nombre')
    nivdes_porcentajeminimo = models.DecimalField(db_column='nivdes_porcentajeMinimo', max_digits=12, decimal_places=2, db_comment='PorcentajeMinimo')  # Field name made lowercase.
    nivdes_porcentajemaximo = models.DecimalField(db_column='nivdes_porcentajeMaximo', max_digits=12, decimal_places=2, db_comment='PorcentajeMaximo')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'bas_nivel_desperdicio'


class BasRecomendacion(models.Model):
    rec_id = models.AutoField(primary_key=True, db_comment='Id')
    rec_nombre = models.CharField(max_length=255, db_comment='Nombre')
    rec_fechageneracion = models.DateField(db_column='rec_fechaGeneracion', db_comment='FechaGeneracion')  # Field name made lowercase.
    rec_fechainicio = models.DateField(db_column='rec_fechaInicio', db_comment='FechaInicio')  # Field name made lowercase.
    rec_fechafin = models.DateField(db_column='rec_fechaFin', db_comment='FechaFin')  # Field name made lowercase.
    rec_porcentajedesperdicio = models.DecimalField(db_column='rec_porcentajeDesperdicio', max_digits=12, decimal_places=2, db_comment='PorcentajeDesperdicio')  # Field name made lowercase.
    rec_cantidadrecomendacion = models.DecimalField(db_column='rec_cantidadRecomendacion', max_digits=12, decimal_places=2, db_comment='CantidadRecomendacion')  # Field name made lowercase.
    rec_fkestadorecomendacion = models.ForeignKey(BasEstadoRecomendacion, models.DO_NOTHING, db_column='rec_fkestadoRecomendacion', db_comment='EstadoRecomendacion')  # Field name made lowercase.
    rec_fkalimento = models.ForeignKey(BasAlimento, models.DO_NOTHING, db_column='rec_fkalimento', db_comment='Alimento')
    rec_fkniveldesperdicio = models.ForeignKey(BasNivelDesperdicio, models.DO_NOTHING, db_column='rec_fknivelDesperdicio', db_comment='NivelDesperdicio')  # Field name made lowercase.
    rec_fkcafeteria = models.ForeignKey(BasCafeteria, models.DO_NOTHING, db_column='rec_fkcafeteria', db_comment='Cafeteria')

    class Meta:
        managed = False
        db_table = 'bas_recomendacion'


class BasRegistroProduccion(models.Model):
    regpro_id = models.AutoField(primary_key=True, db_comment='Id')
    regpro_fechaproduccion = models.DateField(db_column='regpro_fechaProduccion', db_comment='FechaProduccion')  # Field name made lowercase.
    regpro_fechahoraregistro = models.DateTimeField(db_column='regpro_fechaHoraRegistro', db_comment='FechaHoraRegistro')  # Field name made lowercase.
    regpro_cantidadpreparada = models.DecimalField(db_column='regpro_cantidadPreparada', max_digits=12, decimal_places=2, db_comment='CantidadPreparada')  # Field name made lowercase.
    regpro_cantidadvendida = models.DecimalField(db_column='regpro_cantidadVendida', max_digits=12, decimal_places=2, db_comment='CantidadVendida')  # Field name made lowercase.
    regpro_cantidadsobrante = models.DecimalField(db_column='regpro_cantidadSobrante', max_digits=12, decimal_places=2, db_comment='CantidadSobrante')  # Field name made lowercase.
    regpro_fkalimento = models.ForeignKey(BasAlimento, models.DO_NOTHING, db_column='regpro_fkalimento', db_comment='Alimento')
    regpro_fkusuario = models.ForeignKey('BasUsuario', models.DO_NOTHING, db_column='regpro_fkusuario', db_comment='Usuario')
    regpro_fkcafeteria = models.ForeignKey(BasCafeteria, models.DO_NOTHING, db_column='regpro_fkcafeteria', db_comment='Cafeteria')

    class Meta:
        managed = False
        db_table = 'bas_registro_produccion'


class BasRegistroProduccionMotivoDesperdicio(models.Model):
    regpro_fkregistroproduccion = models.ForeignKey(BasRegistroProduccion, models.DO_NOTHING, db_column='regpro_fkregistroProduccion', db_comment='RegistroProduccion')  # Field name made lowercase.
    regpro_fkmotivodesperdicio = models.ForeignKey(BasMotivoDesperdicio, models.DO_NOTHING, db_column='regpro_fkmotivoDesperdicio', db_comment='MotivoDesperdicio')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'bas_registro_produccion_motivo_desperdicio'


class BasRol(models.Model):
    rol_id = models.AutoField(primary_key=True, db_comment='Id')
    rol_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'bas_rol'


class BasTipoAlimento(models.Model):
    tipali_id = models.AutoField(primary_key=True, db_comment='Id')
    tipali_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'bas_tipo_alimento'


class BasTurno(models.Model):
    tur_id = models.AutoField(primary_key=True, db_comment='Id')
    tur_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = True
        db_table = 'bas_turno'


class BasUnidadMedida(models.Model):
    unimed_id = models.AutoField(primary_key=True, db_comment='Id')
    unimed_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'bas_unidad_medida'


class BasUsuario(models.Model):
    usu_id = models.AutoField(primary_key=True, db_comment='Id')
    usu_nombre = models.CharField(max_length=255, db_comment='Nombre')
    usu_correo = models.CharField(max_length=255, db_comment='Correo')
    usu_contrasenia = models.CharField(max_length=255, db_comment='Contrasenia')

    class Meta:
        managed = False
        db_table = 'bas_usuario'


class BasUsuarioCafeteria(models.Model):
    usucaf_fkusuario = models.ForeignKey(BasUsuario, models.DO_NOTHING, db_column='usucaf_fkusuario', db_comment='Usuario')
    usucaf_fkcafeteria = models.ForeignKey(BasCafeteria, models.DO_NOTHING, db_column='usucaf_fkcafeteria', db_comment='Cafeteria')
    usucaf_fkrol = models.ForeignKey(BasRol, models.DO_NOTHING, db_column='usucaf_fkrol', db_comment='Rol')

    class Meta:
        managed = False
        db_table = 'bas_usuario_cafeteria'
