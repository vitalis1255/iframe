{%extends ("layout.html")%}
{%block content%}
<html>
    <head>
        <meta http-equiv="content-type" content="text/html;charset=utf-8">
        <title>Home Page</title>
        <link rel="stylesheet" href="{{url_for('static',filename='css/mine.css')}}"/>
        <style type="text/css" media="screen">
            body{background-color: #E67B34;
            }
        </style>
    <script type="text/javascript">
        /*How to comment in javascript*/
        /*write something here...*/
    </script>
    </head>
    <body>
        <!--How to comment in html-->
        <!--
        HTML5 proposes two new attributes for the iframe element: seamless and sandbox. 
        The seamless attribute effectively renders the iframe as an inline include, which allows 
        the parent document’s CSS to affect the contents of the iframe:
        -->
        <iframe src="{{url_for('home')}}" name="thisframe" width="300" height="300" seamless="seamless">Learn</iframe>

        <!--
        The sandbox attribute “sandboxes” the iframe, essentially preventing it from pulling in 
        content from any source other than the iframe itself. Used without attributes, sandbox has 
        the following effects on the iframe:
        • New windows cannot be created from within the iframe.
        • Plug-ins are prohibited; embed, object, and applet will not function in  
        a sandboxed iframe.
        • Nested inline frames are prohibited.
        • A completely sandboxed iframe is considered, in essence, a new subdomain on the 
        client side. Access to JavaScript is not allowed; cookies can’t be read or written.
        • A completely sandboxed inline frame cannot submit forms or run scripts.
        These prohibitions can be “turned off” using a number of attributes:
        • allow-same-origin allows the iframe to pull in content from elsewhere in the 
        same domain.
        • allow-forms permits the submission of forms in the sandboxed iframe.
        • allow-scripts allows the sandboxed iframe to run scripts from the same domain.
        These attributes can be used separately, or together as space-separated values. The order of 
        the attributes does not affect any functionality.
        -->
        <iframe src="{{url_for('contact')}}" sandbox="allow-same-origin allow-scripts" width="300" height="300"></iframe>
        <iframe src="{{url_for('home')}}" sandbox="allow-forms" width="300" height="300"></iframe>
        <iframe src="{{url_for('static',filename='izu.jpg')}}" seamless="seamless" width="300" height="300"></iframe>
        <iframe src="{{url_for('static',filename='NYSC.jpg')}}" sandbox="allow-same-origin allow-scripts" width="300" height="300"></iframe>
        <!--iframe with its attributes;seamless and sandbox can be used to link a page,image,etc. It makes use of src-->
</body>
</html>
{%endblock%}
