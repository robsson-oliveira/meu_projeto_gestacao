from django.core.management.base import BaseCommand
from semana.models import SemanaInfo

DATA = [
    (10, 'Ácido fólico, ferro, vitamina D, cálcio, proteínas', '3,5 a 4 cm (tamanho de um morango)',
     'Formação de ossos e cartilagens, canais auditivos, narinas e cotovelos; desenvolvimento dos músculos faciais e maxilares; coração completamente formado e batendo entre 140 a 170 bpm; início da produção de sucos digestivos e urina pelos rins; início da produção de testosterona nos meninos',
     'Enjoos matinais, azia, vontade frequente de urinar, dor na pelve devido ao crescimento do útero'),
    (11, 'Ácido fólico, ferro, vitamina C, cálcio, proteínas', '5 cm (tamanho de um figo)',
     'O embrião agora é chamado de feto; crescimento rápido; desenvolvimento dos dedos das mãos e dos pés; início da formação das unhas; os órgãos internos continuam a se desenvolver',
     'Redução dos enjoos matinais, aumento de energia, sensibilidade nos seios'),
    (12, 'Ácido fólico, ferro, vitamina A, cálcio, proteínas', '6,1 cm (tamanho de uma ameixa)',
     'Quase todos os órgãos e estruturas do feto estão formados; dedos das mãos e pés separados; início do crescimento de pelos e unhas; útero começa a se expandir para fora dos ossos pélvicos',
     'Diminuição dos enjoos, aumento do apetite, mudanças de humor'),
    (13, 'Ácido fólico, ferro, vitamina B6, cálcio, proteínas', '7,4 cm (tamanho de um pêssego)',
     'Formação das cordas vocais; rosto com aparência mais humana; olhos em posição definitiva; intestinos completamente dentro do corpo; fígado começa a secretar bile; pâncreas inicia a produção de insulina',
     'Aumento da energia, melhora do humor, possível aparecimento de estrias'),
    (14, 'Ácido fólico, ferro, vitamina D, cálcio, proteínas', '8,0 a 9,3 cm (tamanho de uma laranja)',
     'Início dos movimentos respiratórios; olhos e ouvidos continuam a se desenvolver; desenvolvimento do lanugo (pelos finos que cobrem o corpo); início dos reflexos de sucção e deglutição',
     'Barriga mais saliente, azia, digestão mais lenta, prisão de ventre'),
    (15, 'Ácido fólico, ferro, vitamina C, cálcio, proteínas', '10,1 cm (tamanho de uma maçã)',
     'O bebê já movimenta todo o corpo e começa a ouvir sons de fora da barriga, como a voz e o coração da mãe.',
     'Dor pélvica, prisão de ventre e veias dilatadas nas pernas.'),
    (16, 'Ácido fólico, ferro, vitamina D, cálcio, proteínas', '11,6 cm (tamanho de um abacate)',
     'O bebê está bem ativo e se movimentando; esses movimentos já podem ser sentidos por algumas mulheres.',
     'Dificuldade para dormir, cãibras, varizes e aumento do apetite.'),
    (17, 'Ácido fólico, ferro, vitamina B6, cálcio, proteínas', '13 cm (tamanho de uma pera)',
     'O bebê começa a acumular gordura sob a pele e os ossos continuam a se desenvolver.',
     'Dores nas costas, aumento do peso e alterações na pele.'),
    (18, 'Ácido fólico, ferro, vitamina A, cálcio, proteínas', '14,2 cm (tamanho de uma batata-doce)',
     'O bebê está se mexendo muito, o que já pode ser percebido por algumas mulheres como pequenas vibrações na barriga.',
     'Tontura e dor nas costas, mas a azia e a queimação melhoram.'),
    (19, 'Ácido fólico, ferro, vitamina C, cálcio, proteínas', '15,3 cm (tamanho de uma manga)',
     'O bebê já tem impressões digitais formadas e os órgãos sensoriais estão se desenvolvendo rapidamente.',
     'Dores abdominais leves, aumento do apetite e mudanças de humor.'),
    (20, 'Ácido fólico, ferro, vitamina D, cálcio, proteínas', '16,4 cm (tamanho de uma banana)',
     'O bebê já responde a sons e luzes; o sistema nervoso está em pleno desenvolvimento.',
     'Inchaço nos pés e tornozelos, dores nas costas e aumento da frequência urinária'),
    (21, 'Ácido fólico, ferro, cálcio, vitamina D, ômega-3, proteínas', '26 cm (tamanho de uma cenoura)',
     'O bebê já escuta sons externos e reconhece a voz da mãe; os ossos estão se fortalecendo e o sistema digestivo está em funcionamento, com o bebê engolindo líquido amniótico.',
     'Cãibras nas pernas, inchaço nos tornozelos, dificuldade para dormir.'),
    (22, 'Ácido fólico, ferro, cálcio, vitamina C, proteínas', '27,8 cm (tamanho de uma cenoura comprida)',
     'Os movimentos do bebê são mais intensos e a coordenação motora está se desenvolvendo. Os pulmões continuam a amadurecer.',
     'Inchaço nas mãos e pés, sensação de cansaço, mais dificuldade para respirar.'),
    (23, 'Ácido fólico, ferro, cálcio, vitamina D, proteínas', '28,9 cm (tamanho de uma batata-doce)',
     'O bebê já tem os cinco sentidos mais desenvolvidos, podendo responder a estímulos externos como luz e som. O esqueleto começa a se fortalecer e o cabelo começa a crescer.',
     'Maior desconforto devido ao aumento do útero, dores nas costas, tontura.'),
    (24, 'Ácido fólico, ferro, cálcio, vitamina C, proteínas, vitamina K', '30 cm (tamanho de uma espiga de milho)',
     'A gordura subcutânea começa a se acumular, o que vai ajudar a regular a temperatura do bebê após o nascimento. O bebê começa a abrir e fechar as mãos.',
     'Inchaço nos tornozelos e pés, cãibras, e aumento da frequência urinária.'),
    (25, 'Ácido fólico, ferro, cálcio, proteínas, vitamina D', '31 cm (tamanho de uma beterraba)',
     'O bebê já está mais ativo e pode começar a mover os olhos; a pele ainda é fina, mas começa a acumular gordura. O cabelo da cabeça continua a crescer.',
     'Dificuldade para se mover, aumento da barriga e dificuldades para encontrar posição confortável ao dormir.'),
    (26, 'Ácido fólico, ferro, cálcio, proteínas, vitamina C, vitamina D', '33 cm (tamanho de uma abóbora)',
     'Os pulmões continuam a se desenvolver e o bebê pode começar a respirar um pouco de líquido amniótico. A gordura começa a se acumular sob a pele, ajudando a regular a temperatura após o nascimento.',
     'Aumento do volume abdominal, inchaço nas pernas e cãibras.'),
    (27, 'Ácido fólico, ferro, cálcio, proteínas, ômega-3, vitamina D', '34 cm (tamanho de uma couve-flor)',
     'O bebê começa a ter mais controle sobre seus movimentos e começa a interagir com o ambiente. O cérebro e os pulmões continuam a amadurecer.',
     'Frequente cansaço, dificuldades para dormir, aumento das contrações de Braxton Hicks.'),
    (28, 'Ácido fólico, ferro, cálcio, vitamina D, proteínas', '35,5 cm (tamanho de um pepino)',
     'O bebê já pode ter os olhos abertos e começa a ter um ciclo de sono e vigília. A pele fica mais espessa, e os ossos continuam a se endurecer.',
     'Cansaço extremo, dor nas costas, sensação de calor intenso e dificuldade para respirar.'),
    (29, 'Ácido fólico, ferro, cálcio, proteínas, vitamina A, vitamina C', '36,5 cm (tamanho de um melão)',
     'A coordenação motora do bebê está melhorando, e ele começa a ter mais espaço para se mover. O cabelo da cabeça está mais visível e a produção de gordura continua.',
     'Aumento do peso, inchaço nas mãos e pés, dores no corpo, especialmente nas costas.'),
    (30, 'Ácido fólico, ferro, cálcio, vitamina D, ômega-3, proteínas', '37,6 cm (tamanho de um pepino japonês)',
     'O bebê já está praticamente formado e seus órgãos estão funcionando, mas continua a ganhar peso e amadurecer. O desenvolvimento do cérebro acelera.',
     'Cansaço, dificuldade para encontrar posição confortável, vontade frequente de urinar.'),
    (31, 'Ácido fólico, ferro, cálcio, vitamina C, proteínas, vitamina D', '38,1 cm (tamanho de uma abóbora)',
     'Os pulmões estão praticamente prontos para o nascimento. O bebê agora tem mais reservas de gordura para o nascimento.',
     'Aumento do desconforto devido ao tamanho da barriga, cansaço extremo, dificuldades para se mover.'),
    (32, 'Ácido fólico, ferro, cálcio, proteínas, ômega-3', '39 cm (tamanho de uma melancia pequena)',
     'O bebê começa a se posicionar para o nascimento, com a cabeça voltada para baixo. Os ossos continuam a se fortalecer e o bebê fica cada vez mais apertado no útero.',
     'Dificuldades respiratórias, cansaço extremo, movimentos mais limitados devido ao crescimento do bebê.'),
    (33, 'Ácido fólico, ferro, cálcio, proteínas, vitamina D', '40,5 cm (tamanho de uma cenoura grande)',
     'O bebê já está muito próximo de estar pronto para o nascimento. A maioria dos sistemas do corpo já está funcional, com exceção dos pulmões, que ainda precisam amadurecer completamente.',
     'Dor nas costas, dificuldade para dormir, cãibras, aumento do volume abdominal.'),
    (34, 'Ácido fólico, ferro, cálcio, proteínas, vitamina A, vitamina D', '41,5 cm (tamanho de uma espiga de milho)',
     'O bebê continua a crescer e ganhar peso. Ele começa a armazenar mais gordura e seus pulmões amadurecem para garantir que ele possa respirar por conta própria ao nascer.',
     'Aumento do desconforto abdominal, aumento da frequência das contrações de Braxton Hicks.'),
    (35, 'Ácido fólico, ferro, cálcio, proteínas, vitamina C, vitamina K', '42,5 cm (tamanho de uma abóbora)',
     'Os movimentos do bebê continuam, mas começam a diminuir devido ao espaço limitado. O bebê já tem cabelos e unhas bem desenvolvidos.',
     'Mais cansaço, aumento da frequência urinária, desconforto físico devido ao peso.'),
    (36, 'Ácido fólico, ferro, cálcio, proteínas, vitamina D', '43 cm (tamanho de uma melancia média)',
     'O bebê já está bem posicionado para o nascimento e sua pele está mais firme, com menos rugas. O bebê também começa a engolir mais líquido amniótico.',
     'Inchaço, cansaço, dores nas articulações e nas costas.'),
    (37, 'Ácido fólico, ferro, cálcio, proteínas, vitamina C', '44 cm (tamanho de um pepino grande)',
     'Os pulmões continuam a amadurecer e o bebê agora tem mais gordura para se proteger após o nascimento. O sistema nervoso também está quase completamente desenvolvido.',
     'Aumento da pressão nas costas, dificuldades para respirar, necessidade de fazer pausas ao caminhar.'),
    (38, 'Ácido fólico, ferro, cálcio, proteínas, vitamina D', '45 cm (tamanho de uma batata-doce grande)',
     'O bebê já está praticamente pronto para nascer, com todos os sistemas funcionais, embora o cérebro ainda continue a se desenvolver. O bebê ganha peso rapidamente.',
     'Sensação de cansaço, dificuldade para dormir, desconforto na barriga.'),
    (39, 'Ácido fólico, ferro, cálcio, proteínas, vitamina A', '46 cm (tamanho de um abacaxi)',
     'O bebê está bem posicionado e pronto para o nascimento. O nascimento pode ocorrer a qualquer momento.',
     'Frequente necessidade de urinar, aumento do cansaço, contrações de Braxton Hicks mais intensas.'),
    (40, 'Ácido fólico, ferro, cálcio, proteínas, vitamina D, ômega-3', '47 cm (tamanho de uma abóbora média)',
     'O bebê já está pronto para o nascimento. O sistema imunológico está se fortalecendo, e ele continua a ganhar peso.',
     'Sensação de alívio quando o bebê nascer, mas o desconforto pode continuar devido às contrações do parto.')
]

class Command(BaseCommand):
    help = 'Popula a tabela SemanaInfo com as semanas 10 a 40'

    def handle(self, *args, **options):
        created = 0
        updated = 0
        for semana, nutrientes, tamanho, desenvolvimento, sintomas in DATA:
            obj, was_created = SemanaInfo.objects.update_or_create(
                semana=semana,
                defaults={
                    'nutrientes': nutrientes,
                    'tamanho_bebe': tamanho,
                    'desenvolvimento': desenvolvimento,
                    'sintomas': sintomas
                }
            )
            if was_created:
                created += 1
            else:
                updated += 1
        self.stdout.write(self.style.SUCCESS(f'Operação concluída: {created} criados, {updated} atualizados.'))