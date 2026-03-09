Settings for PipeNetwork.

**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public class SettingsPipeNetwork : SettingsAmbient
```

#### Visual Basic

```
Public Class SettingsPipeNetwork _
	Inherits SettingsAmbient
```

#### Visual C++

```
public ref class SettingsPipeNetwork : public SettingsAmbient
```

## Examples

CopyC#

```
1SettingsPipeNetwork oSettingsPipeNetwork = doc.Settings.GetSettings<SettingsPipeNetwork>() as SettingsPipeNetwork;
2ed.WriteMessage("Using pipe rules: {0}\n", oSettingsPipeNetwork.Rules.Pipe.Value.ToString());
3
4//  Set the default units used for pipes in this document.
5oSettingsPipeNetwork.Angle.Unit.Value = Autodesk.Civil.AngleUnitType.Radian;
6oSettingsPipeNetwork.Coordinate.Unit.Value = Autodesk.Civil.LinearUnitType.Foot;
7oSettingsPipeNetwork.Distance.Unit.Value = Autodesk.Civil.LinearUnitType.Foot;
```

## Inheritance Hierarchy

System.Object\
  System.MarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        [Autodesk.Civil.Settings.SettingsAmbient](SettingsAmbient.md)\
          Autodesk.Civil.Settings.SettingsPipeNetwork\
            [Autodesk.Civil.Settings.SettingsCmdAddNetworkPartPlanLabel](SettingsCmdAddNetworkPartPlanLabel.md)\
            [Autodesk.Civil.Settings.SettingsCmdAddNetworkPartProfLabel](SettingsCmdAddNetworkPartProfLabel.md)\
            [Autodesk.Civil.Settings.SettingsCmdAddNetworkPartSectLabel](SettingsCmdAddNetworkPartSectLabel.md)\
            [Autodesk.Civil.Settings.SettingsCmdAddNetworkPartsToProf](SettingsCmdAddNetworkPartsToProf.md)\
            [Autodesk.Civil.Settings.SettingsCmdAddNetworkPipeTable](SettingsCmdAddNetworkPipeTable.md)\
            [Autodesk.Civil.Settings.SettingsCmdAddNetworkPlanLabels](SettingsCmdAddNetworkPlanLabels.md)\
            [Autodesk.Civil.Settings.SettingsCmdAddNetworkProfLabels](SettingsCmdAddNetworkProfLabels.md)\
            [Autodesk.Civil.Settings.SettingsCmdAddNetworkSectLabels](SettingsCmdAddNetworkSectLabels.md)\
            [Autodesk.Civil.Settings.SettingsCmdAddNetworkStructTable](SettingsCmdAddNetworkStructTable.md)\
            [Autodesk.Civil.Settings.SettingsCmdAddSpanningPipePlanLabel](SettingsCmdAddSpanningPipePlanLabel.md)\
            [Autodesk.Civil.Settings.SettingsCmdAddSpanningPipeProfLabel](SettingsCmdAddSpanningPipeProfLabel.md)\
            [Autodesk.Civil.Settings.SettingsCmdCreateAlignFromNetwork](SettingsCmdCreateAlignFromNetwork.md)\
            [Autodesk.Civil.Settings.SettingsCmdCreateInterferenceCheck](SettingsCmdCreateInterferenceCheck.md)\
            [Autodesk.Civil.Settings.SettingsCmdCreateNetwork](SettingsCmdCreateNetwork.md)\
            [Autodesk.Civil.Settings.SettingsCmdCreateNetworkFromObject](SettingsCmdCreateNetworkFromObject.md)\
            [Autodesk.Civil.Settings.SettingsCmdCreateNetworkPartsList](SettingsCmdCreateNetworkPartsList.md)\
            [Autodesk.Civil.Settings.SettingsCmdCreateNetworkPartsListFull](SettingsCmdCreateNetworkPartsListFull.md)\
            [Autodesk.Civil.Settings.SettingsCmdCreateNetworkReference](SettingsCmdCreateNetworkReference.md)\
            [Autodesk.Civil.Settings.SettingsCmdEditInStormSewers](SettingsCmdEditInStormSewers.md)\
            [Autodesk.Civil.Settings.SettingsCmdExportStormSewerData](SettingsCmdExportStormSewerData.md)\
            [Autodesk.Civil.Settings.SettingsCmdImportStormSewerData](SettingsCmdImportStormSewerData.md)\
            [Autodesk.Civil.Settings.SettingsCmdRenamePipeNetworkParts](SettingsCmdRenamePipeNetworkParts.md)\
            [Autodesk.Civil.Settings.SettingsCmdResetAnchorPipe](SettingsCmdResetAnchorPipe.md)\
            [Autodesk.Civil.Settings.SettingsCmdShowSpanningPipes](SettingsCmdShowSpanningPipes.md)\

## See Also

[SettingsPipeNetwork Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/a72124c2-7ec7-e49f-03e2-3bb48df4a030.htm)

[Autodesk.Civil.Settings Namespace](_index.md)
