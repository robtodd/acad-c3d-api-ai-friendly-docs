Used to control the visual style of a roadway link (Link) object.

**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public sealed class LinkStyle : SubassemblySubentityStyle
```

#### Visual Basic

```
Public NotInheritable Class LinkStyle _
	Inherits SubassemblySubentityStyle
```

#### Visual C++

```
public ref class LinkStyle sealed : public SubassemblySubentityStyle
```

## Examples

CopyC#

```
1// Add a new link style to the document:
2objId = doc.Styles.LinkStyles.Add("Style2");
3LinkStyle oLinkStyle = ts.GetObject(objId, OpenMode.ForWrite) as LinkStyle;
4oLinkStyle.LinkDisplayStylePlan.Color = Color.FromColorIndex(ColorMethod.ByAci, 80);
5oLinkStyle.LinkDisplayStylePlan.Visible = true;
6
7ts.Commit();
```

## Inheritance Hierarchy

System.Object\
  System.MarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServices.DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.Styles.StyleBase](StyleBase.md)\
                [Autodesk.Civil.DatabaseServices.Styles.SubassemblySubentityStyle](SubassemblySubentityStyle.md)\
                  Autodesk.Civil.DatabaseServices.Styles.LinkStyle\

## See Also

[LinkStyle Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/431a2a5d-7f99-b5a4-c34e-7d4636a50732.htm)

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
