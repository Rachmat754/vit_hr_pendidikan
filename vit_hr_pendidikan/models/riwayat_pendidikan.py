from odoo import models, fields, api, _
from odoo.exceptions import ValidationError

class VitRiwayat_pendidikan(models.Model) :
    _name = "vit.riwayat_pendidikan"
    _description = "vit.riwayat_pendidikan"

    gelar = fields.Many2one(comodel_name="vit.gelar",
                            required=True, copy=False, string=_("Gelar"))
    tahun_mulai = fields.Integer( string=_("Tahun Mulai"))
    tahun_selesai = fields.Integer( string=_("Tahun Selesai"))
    ipk = fields.Float( string=_("IPK"))
    keterangan = fields.Char( string=_("Keterangan"))
    employee_id = fields.Many2one(comodel_name="hr.employee", string=_("Employee"))
    institusi_id = fields.Many2one(comodel_name="res.partner", string=_("Institusi"))

    # ================================================
    # CARA 1: PYTHON CONSTRAINT (Validasi di Level Aplikasi)
    # ================================================
    @api.constrains('ipk', 'tahun_mulai', 'tahun_selesai')
    def _check_ipk_and_tahun(self):
        """
        Validasi:
        1. IPK harus diisi (tidak boleh NULL/False)
        2. IPK harus >= 2.0
        3. tahun_selesai harus > tahun_mulai
        4. Selisih tahun_selesai - tahun_mulai > 3 tahun
        """
        for record in self:
            # Validasi 1: IPK harus diisi
            if not record.ipk:
                raise ValidationError(_("IPK harus diisi! Silahkan masukkan nilai IPK."))

            # Validasi 2: IPK >= 2.0
            if record.ipk < 2.0:
                raise ValidationError(_("Nilai IPK harus >= 2.0. Nilai Anda: %s") % record.ipk)

            # Validasi 3 & 4: Memastikan tahun_mulai dan tahun_selesai diisi
            if not record.tahun_mulai or not record.tahun_selesai:
                raise ValidationError(_("Tahun Mulai dan Tahun Selesai harus diisi!"))

            # Validasi 3: tahun_selesai > tahun_mulai
            if record.tahun_selesai <= record.tahun_mulai:
                raise ValidationError(
                    _("Tahun Selesai (%s) harus lebih besar dari Tahun Mulai (%s)!")
                    % (record.tahun_selesai, record.tahun_mulai)
                )

            # Validasi 4: tahun_selesai - tahun_mulai > 3 tahun
            selisih_tahun = record.tahun_selesai - record.tahun_mulai
            if selisih_tahun <= 3:
                raise ValidationError(
                    _("Lama studi harus lebih dari 3 tahun! Saat ini: %s tahun. (Tahun Mulai: %s, Tahun Selesai: %s)")
                    % (selisih_tahun, record.tahun_mulai, record.tahun_selesai)
                )


